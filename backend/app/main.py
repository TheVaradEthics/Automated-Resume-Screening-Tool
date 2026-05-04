from pathlib import Path
from typing import List, Optional
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from app.models import AnalyzeResponse, HealthResponse
from app.services.text_extractor import extract_text_from_bytes
from app.services.resume_analyzer import parse_required_skills, calculate_scores, save_report

BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_DIR = BASE_DIR / "sample_resumes"
OUTPUT_DIR = BASE_DIR / "outputs"

app = FastAPI(
    title="Automated Resume Screening Tool API",
    description="FastAPI backend for resume parsing, skill matching, scoring, ranking, and CSV report generation.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_model=HealthResponse)
def root():
    return {"status": "ok", "message": "Automated Resume Screening Tool API is running."}

@app.get("/health", response_model=HealthResponse)
def health():
    return {"status": "healthy", "message": "Backend connected successfully."}

@app.get("/api/default-job")
def default_job():
    return {
        "title": "Python Data Analyst",
        "job_description": "We are hiring a Python Data Analyst with Python, SQL, Pandas, NumPy, Excel, Power BI, Machine Learning, data cleaning, dashboarding, and strong communication skills. Minimum 2 years experience preferred.",
        "required_skills": "python, sql, pandas, numpy, excel, power bi, machine learning, data analysis, communication",
        "min_score": 60
    }

@app.get("/api/sample-resumes")
def sample_resumes():
    files = sorted([p.name for p in SAMPLE_DIR.glob("*.txt")])
    return {"count": len(files), "files": files}

@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze_resumes(
    job_description: str = Form(...),
    required_skills: str = Form(""),
    min_score: float = Form(60),
    use_samples: bool = Form(False),
    files: Optional[List[UploadFile]] = File(None)
):
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="Job description is required.")

    resumes = []

    if files:
        for uploaded in files:
            content = await uploaded.read()
            if not content:
                continue
            try:
                text = extract_text_from_bytes(uploaded.filename, content)
            except ValueError as exc:
                raise HTTPException(status_code=400, detail=str(exc))
            if text.strip():
                resumes.append({"file_name": uploaded.filename, "text": text})

    if use_samples or not resumes:
        for path in sorted(SAMPLE_DIR.glob("*.txt")):
            resumes.append({"file_name": path.name, "text": path.read_text(encoding="utf-8")})

    if not resumes:
        raise HTTPException(status_code=400, detail="Upload at least one valid resume or enable sample resumes.")

    skills = parse_required_skills(required_skills, job_description)
    results = calculate_scores(job_description, resumes, skills, min_score)
    report_file = save_report(results, str(OUTPUT_DIR))

    data = [r.__dict__ for r in results]
    shortlisted = sum(1 for r in results if r.decision == "Shortlisted")
    rejected = len(results) - shortlisted

    return {
        "total_resumes": len(results),
        "shortlisted_count": shortlisted,
        "rejected_count": rejected,
        "report_file": report_file,
        "results": data
    }

@app.get("/api/download-report")
def download_report():
    report_path = OUTPUT_DIR / "resume_screening_report.csv"
    if not report_path.exists():
        raise HTTPException(status_code=404, detail="Report not generated yet. Run analysis first.")
    return FileResponse(report_path, media_type="text/csv", filename="resume_screening_report.csv")
