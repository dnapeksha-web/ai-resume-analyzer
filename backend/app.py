from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Extract text from PDF
def extract_text(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text.lower()

# Skill matching
def calculate_ats_score(resume_text, job_description):

    skills = [
        "python",
        "react",
        "javascript",
        "html",
        "css",
        "fastapi",
        "machine learning",
        "sql",
        "git",
        "mongodb"
    ]

    matched_skills = []

    for skill in skills:
        if skill in resume_text and skill in job_description.lower():
            matched_skills.append(skill)

    score = int((len(matched_skills) / len(skills)) * 100)

    return score, matched_skills

@app.get("/")
def home():
    return {"message": "AI Resume Analyzer Backend Running"}

@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    resume_text = extract_text(file.file)

    score, matched_skills = calculate_ats_score(
        resume_text,
        job_description
    )

    return {
        "ats_score": score,
        "matched_skills": matched_skills,
        "resume_text": resume_text[:500]
    }