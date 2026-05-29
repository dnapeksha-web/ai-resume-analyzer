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
    missing_skills = []

    for skill in skills:

        if skill in job_description.lower():

            if skill in resume_text:
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

    if len(matched_skills) + len(missing_skills) == 0:
        score = 0
    else:
        score = int(
            (len(matched_skills) /
            (len(matched_skills) + len(missing_skills))) * 100
        )

    return score, matched_skills, missing_skills

@app.get("/")
def home():
    return {"message": "AI Resume Analyzer Backend Running"}

@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    resume_text = extract_text(file.file)

    score, matched_skills, missing_skills = calculate_ats_score(
    resume_text,
    job_description
)

    return {
    "ats_score": score,
    "matched_skills": matched_skills,
    "missing_skills": missing_skills,
    "resume_text": resume_text[:500]
}