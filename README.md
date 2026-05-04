# Automated Resume Screening Tool

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green.svg)
![React](https://img.shields.io/badge/React-Frontend-61DAFB.svg)
![Machine Learning](https://img.shields.io/badge/ML-TF--IDF%20%2B%20Cosine%20Similarity-orange.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

## 📌 Project Overview

The **Automated Resume Screening Tool** is an AI/NLP-powered recruitment assistant that helps recruiters, HR teams, and hiring managers automatically evaluate resumes against a given job description.

This project extracts text from resumes, identifies important skills, compares each resume with the job requirement, calculates a matching score, ranks candidates, and generates a shortlist report.

It is designed as a student-friendly but industry-oriented project suitable for GitHub portfolios, Python course submissions, AI/NLP demonstrations, and HR technology use cases.

---

## 🎯 Problem Statement

Recruiters often receive hundreds of resumes for a single job opening. Manually reading every resume is time-consuming, repetitive, and prone to inconsistency.

This project solves that problem by automating the first level of resume screening using Natural Language Processing and Machine Learning techniques.

The system helps answer questions like:

- Which candidate best matches the job description?
- Which resumes contain the required skills?
- Which candidates should be shortlisted?
- Which skills are missing from a candidate profile?
- How can resume screening be made faster and more consistent?

---

## 🚀 Key Features

- Upload and analyze multiple resumes
- Supports TXT, PDF, and DOCX resume formats
- Job description based candidate ranking
- TF-IDF vectorization for text comparison
- Cosine similarity based resume scoring
- Skill matching and missing skill detection
- Shortlist / Reject decision generation
- Candidate ranking table
- CSV report export
- FastAPI backend with Swagger documentation
- React frontend recruiter dashboard
- Clean and professional UI
- Beginner-friendly project structure
- GitHub-ready documentation

---

## 🧠 How It Works

The project follows a simple resume screening pipeline:

```text
Resume Upload
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
Skill Extraction
      ↓
Job Description Matching
      ↓
Similarity Score Calculation
      ↓
Candidate Ranking
      ↓
Shortlist / Reject Decision
      ↓
CSV Report Generation
```

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────┐
                    │   Recruiter / User    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   React Frontend      │
                    │   Recruiter UI        │
                    └──────────┬───────────┘
                               │ REST API
                               ▼
                    ┌──────────────────────┐
                    │   FastAPI Backend     │
                    └──────────┬───────────┘
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
 ┌────────────────┐   ┌────────────────┐   ┌────────────────┐
 │ Resume Parser  │   │ Skill Matcher  │   │ ML Scoring     │
 │ PDF/DOCX/TXT   │   │ Regex/NLP      │   │ TF-IDF/Cosine  │
 └────────────────┘   └────────────────┘   └────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Ranking & CSV Report │
                    └──────────────────────┘
```

---

## 🛠️ Tech Stack

### Backend

- Python
- FastAPI
- Uvicorn
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- pdfplumber
- python-docx
- Regex

### Frontend

- React
- Vite
- JavaScript
- CSS
- Fetch API

### Tools

- VS Code
- Git & GitHub
- Swagger UI
- CSV reports

---

## 📁 Project Structure

```text
Automated-Resume-Screening-Tool/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── services/
│   │   │   ├── parser.py
│   │   │   ├── matcher.py
│   │   │   └── scorer.py
│   │   └── utils/
│   │       └── helpers.py
│   │
│   ├── uploads/
│   ├── outputs/
│   ├── sample_resumes/
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   │
│   ├── public/
│   ├── package.json
│   ├── vite.config.js
│   └── README.md
│
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/automated-resume-screening-tool.git
cd automated-resume-screening-tool
```

---

## ▶️ Backend Setup

### 2. Go to Backend Folder

```bash
cd backend
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

Backend will start at:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 💻 Frontend Setup

### 1. Go to Frontend Folder

Open a new terminal:

```bash
cd frontend
```

### 2. Install Node Dependencies

```bash
npm install
```

### 3. Run Frontend

```bash
npm run dev
```

Frontend will start at:

```text
http://localhost:5173
```

---

## 📤 How to Use the Project

1. Start the FastAPI backend.
2. Start the React frontend.
3. Enter or select a job description.
4. Upload sample resumes in TXT, PDF, or DOCX format.
5. Click the screening/analyze button.
6. View candidate scores, matched skills, missing skills, and shortlist status.
7. Download the CSV report.

---

## 📊 Sample Job Description

```text
We are hiring a Python Developer with knowledge of Python, SQL, Machine Learning,
Pandas, NumPy, FastAPI, Data Analysis, and Git. The candidate should have good
problem-solving skills and basic experience in building backend APIs.
```

---

## 📈 Sample Output

| Rank | Candidate | Score | Matched Skills | Status |
|---|---|---:|---|---|
| 1 | varad_python_developer_resume.txt | 87.45% | Python, SQL, Machine Learning, FastAPI | Shortlisted |
| 2 | neha_ai_ml_resume.txt | 78.20% | Python, Machine Learning, NLP | Shortlisted |
| 3 | aarti_data_analyst_resume.txt | 65.10% | SQL, Python, Data Analysis | Review |
| 4 | rohan_frontend_developer_resume.txt | 42.75% | Git, REST API | Rejected |
| 5 | sameer_java_backend_resume.txt | 38.50% | Git, REST API, Backend | Rejected |

---

## 📄 CSV Report

The system generates a CSV report containing:

- Candidate name
- Resume file name
- Matching score
- Matched skills
- Missing skills
- Shortlist decision
- Ranking position

Example file:

```text
outputs/resume_screening_report.csv
```

---

## 📸 Screenshots to Add

Create a `screenshots/` folder and add the following screenshots:

```text
screenshots/
│
├── backend_swagger.png
├── frontend_dashboard.png
├── resume_upload.png
├── ranking_results.png
├── csv_report.png
└── github_repo_preview.png
```

You can then display them in the README like this:

```md
![Dashboard Screenshot](screenshots/frontend_dashboard.png)
```

---

## 🎓 Learning Outcomes

By completing this project, you learn:

- Resume text extraction from PDF, DOCX, and TXT files
- Natural Language Processing basics
- Text cleaning and preprocessing
- TF-IDF vectorization
- Cosine similarity
- Skill matching logic
- Candidate ranking system
- CSV report generation
- FastAPI backend development
- React frontend integration
- GitHub project documentation

---

## 🧪 Testing Strategy

Test the project using multiple resumes:

- Python Developer resume
- Data Analyst resume
- Frontend Developer resume
- Java Backend Developer resume
- AI/ML Engineer resume

Then compare all resumes against different job descriptions.

Example job roles:

- Python Developer
- Data Analyst
- Machine Learning Engineer
- Frontend Developer
- Backend Developer

---

## 🔐 Ethical Considerations

Automated resume screening should be used carefully and fairly. This project is built for educational purposes and should not make final hiring decisions without human review.

The system should not use or rank candidates based on:

- Gender
- Religion
- Caste
- Race
- Age
- Marital status
- Personal background

The tool should focus only on job-relevant factors such as skills, experience, education, and job description relevance.

---

## 🚀 Future Enhancements

- Add login system for recruiters
- Add database storage using SQLite or PostgreSQL
- Add advanced NLP using spaCy
- Add semantic embeddings using Sentence Transformers
- Add candidate profile extraction
- Add experience and education extraction
- Add recruiter feedback system
- Add charts and analytics dashboard
- Add Docker deployment
- Add cloud deployment on Render or Railway

---

## 🧑‍💼 Interview Explanation

### Explain Your Project

I built an Automated Resume Screening Tool that helps recruiters shortlist candidates faster. The system takes resumes and a job description as input. It extracts resume text from PDF, DOCX, or TXT files, cleans the text, identifies matching skills, and calculates a similarity score using TF-IDF and cosine similarity. Based on the score, it ranks candidates and generates a shortlist report. I also created a FastAPI backend and React dashboard so recruiters can upload resumes and view ranked results in a professional interface.

---

## ❓ Interview Questions and Answers

### 1. What is an Automated Resume Screening Tool?

It is a software system that automatically analyzes resumes and compares them with a job description to rank candidates based on relevance.

### 2. What problem does this project solve?

It reduces manual resume screening time and helps recruiters quickly identify suitable candidates.

### 3. What is TF-IDF?

TF-IDF stands for Term Frequency-Inverse Document Frequency. It converts text into numerical features and gives importance to meaningful words in a document.

### 4. Why did you use cosine similarity?

Cosine similarity measures how similar two text documents are. In this project, it compares a resume with a job description.

### 5. What file formats does your project support?

The project supports TXT, PDF, and DOCX resume files.

### 6. How are candidates ranked?

Candidates are ranked based on similarity score, matched skills, and job requirement relevance.

### 7. What is the role of FastAPI?

FastAPI is used to create backend APIs for uploading resumes, processing text, calculating scores, and returning ranked results.

### 8. What is the role of React?

React is used to build the recruiter dashboard where users upload resumes and view screening results.

### 9. What are the limitations of this project?

The project depends on resume text quality and keyword-based similarity. It may not fully understand context like advanced ATS systems.

### 10. How can this project be improved?

It can be improved using semantic embeddings, spaCy NLP, better experience extraction, database integration, and deployment.

---

## 📌 GitHub Repository Details

### Repository Name

```text
automated-resume-screening-tool
```

### Description

```text
AI/NLP based resume screening system using Python, FastAPI, React, TF-IDF, cosine similarity, and skill matching.
```

### Topics

```text
python
fastapi
react
machine-learning
nlp
resume-screening
ats
tfidf
cosine-similarity
hr-tech
```

---

## 🤝 Contributing

Contributions are welcome. You can improve the project by adding better NLP models, database support, authentication, dashboard charts, or deployment configuration.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Varad Payghan**

B.Tech Computer Science Student  
Interested in Cybersecurity.

---

## ⭐ Support

If you found this project useful, consider giving it a star on GitHub.
