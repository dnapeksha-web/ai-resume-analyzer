from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pdfplumber
from docx import Document
from io import BytesIO

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Skill database
SKILLS = [
    "python",
    "react",
    "javascript",
    "html",
    "css",
    "fastapi",
    "machine learning",
    "sql",
    "git",
    "mongodb",
    "java",
    "node.js",
    "docker",
    "aws",
    "tensorflow",
]

# PDF extraction
def extract_pdf_text(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text.lower()

# DOCX extraction
def extract_docx_text(file_bytes):
    document = Document(BytesIO(file_bytes))

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text.lower()

# ATS calculation
def calculate_ats_score(resume_text, job_description):

    matched_skills = []
    missing_skills = []

    jd = job_description.lower()

    for skill in SKILLS:

        if skill in jd:

            if skill in resume_text:
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

    total_required = len(matched_skills) + len(missing_skills)

    if total_required == 0:
        score = 0
    else:
        score = int((len(matched_skills) / total_required) * 100)

    return score, matched_skills, missing_skills

@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer Backend Running"
    }

@app.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    try:

        filename = file.filename.lower()

        if filename.endswith(".pdf"):

            resume_text = extract_pdf_text(file.file)

        elif filename.endswith(".docx"):

            file_bytes = await file.read()

            resume_text = extract_docx_text(file_bytes)

        else:
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are supported"
            )

        score, matched_skills, missing_skills = calculate_ats_score(
            resume_text,
            job_description
        )

        return {
            "ats_score": score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )