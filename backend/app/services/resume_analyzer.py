import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Dict
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DEFAULT_SKILLS = [
    "python", "java", "c", "c++", "sql", "mysql", "postgresql", "mongodb",
    "machine learning", "data analysis", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "nlp", "deep learning", "excel", "power bi",
    "tableau", "html", "css", "javascript", "react", "node", "express",
    "fastapi", "flask", "django", "git", "github", "docker", "linux", "aws",
    "azure", "communication", "problem solving", "statistics", "api"
]

STOP_WORDS = {
    "and", "or", "the", "a", "an", "to", "for", "of", "in", "on", "with", "is", "are", "be", "as", "by"
}

@dataclass
class ResumeResult:
    rank: int
    candidate_name: str
    file_name: str
    score: float
    similarity_score: float
    skill_score: float
    experience_years: float
    matched_skills: str
    missing_skills: str
    decision: str
    explanation: str


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_required_skills(skills_raw: str, job_description: str) -> List[str]:
    if skills_raw and skills_raw.strip():
        skills = [s.strip().lower() for s in re.split(r"[,\n]", skills_raw) if s.strip()]
    else:
        jd = clean_text(job_description)
        skills = [skill for skill in DEFAULT_SKILLS if skill in jd]
    # remove duplicates while preserving order
    seen = set()
    output = []
    for skill in skills:
        if skill not in seen and skill not in STOP_WORDS:
            output.append(skill)
            seen.add(skill)
    return output


def extract_candidate_name(file_name: str, text: str) -> str:
    # Prefer first meaningful non-empty line from resume text
    for line in text.splitlines():
        line = line.strip()
        if 2 <= len(line) <= 60 and not any(x in line.lower() for x in ["email", "phone", "resume", "curriculum"]):
            words = line.split()
            if 1 <= len(words) <= 5:
                return line.title()
    return Path(file_name).stem.replace("_", " ").replace("-", " ").title()


def extract_years_experience(text: str) -> float:
    text = text.lower()
    patterns = [
        r"(\d+(?:\.\d+)?)\s*\+?\s*(?:years|year|yrs|yr)\s*(?:of)?\s*(?:experience|exp)?",
        r"experience\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*\+?",
    ]
    values = []
    for pattern in patterns:
        for match in re.finditer(pattern, text):
            try:
                values.append(float(match.group(1)))
            except ValueError:
                pass
    return max(values) if values else 0.0


def match_skills(text: str, required_skills: List[str]) -> Dict[str, List[str]]:
    cleaned = clean_text(text)
    matched = []
    missing = []
    for skill in required_skills:
        escaped = re.escape(skill.lower())
        # phrase skills like machine learning should match exact phrase; symbols like c++ also work
        if re.search(rf"(?<![a-z0-9+#.]){escaped}(?![a-z0-9+#.])", cleaned):
            matched.append(skill)
        else:
            missing.append(skill)
    return {"matched": matched, "missing": missing}


def calculate_scores(job_description: str, resumes: List[Dict], required_skills: List[str], min_score: float) -> List[ResumeResult]:
    cleaned_jd = clean_text(job_description)
    cleaned_resumes = [clean_text(r["text"]) for r in resumes]

    if not cleaned_resumes:
        return []

    corpus = [cleaned_jd] + cleaned_resumes
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    vectors = vectorizer.fit_transform(corpus)
    similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    results = []
    for idx, resume in enumerate(resumes):
        text = resume["text"]
        skill_data = match_skills(text, required_skills)
        matched = skill_data["matched"]
        missing = skill_data["missing"]

        skill_score = len(matched) / max(1, len(required_skills))
        similarity_score = float(similarities[idx])
        years = extract_years_experience(text)

        # Weighted score: semantic match + exact skill coverage + small experience bonus
        experience_bonus = min(years / 5.0, 1.0) * 0.10
        final_score = (similarity_score * 0.55) + (skill_score * 0.35) + experience_bonus
        final_score = max(0.0, min(final_score, 1.0))
        percentage = round(final_score * 100, 2)

        decision = "Shortlisted" if percentage >= min_score else "Rejected"
        explanation = (
            f"Matched {len(matched)}/{len(required_skills)} required skills. "
            f"Similarity score is {round(similarity_score * 100, 2)}%. "
            f"Experience detected: {years} years."
        )

        results.append(ResumeResult(
            rank=0,
            candidate_name=extract_candidate_name(resume["file_name"], text),
            file_name=resume["file_name"],
            score=percentage,
            similarity_score=round(similarity_score * 100, 2),
            skill_score=round(skill_score * 100, 2),
            experience_years=years,
            matched_skills=", ".join(matched) if matched else "None",
            missing_skills=", ".join(missing) if missing else "None",
            decision=decision,
            explanation=explanation
        ))

    results.sort(key=lambda r: r.score, reverse=True)
    for i, result in enumerate(results, start=1):
        result.rank = i
    return results


def save_report(results: List[ResumeResult], output_dir: str = "outputs") -> str:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    report_path = Path(output_dir) / "resume_screening_report.csv"
    df = pd.DataFrame([asdict(r) for r in results])
    df.to_csv(report_path, index=False)
    return str(report_path).replace("\\", "/")
