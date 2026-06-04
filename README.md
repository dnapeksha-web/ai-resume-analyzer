# AI Resume Analyzer

An AI-powered Resume Analyzer built using React and FastAPI.

## Features
- Upload Resume PDF
- ATS Score Calculation
- Skill Matching
- Job Description Comparison
- Resume Text Extraction

## Tech Stack
### Frontend
- React

### Backend
- FastAPI
- Python

### Libraries
- pdfplumber
- FastAPI
- Uvicorn

## Project Structure

```bash
ai-resume-analyzer/
│
├── backend/
├── frontend/
├── README.md
└── .gitignore
```

## Installation

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn pdfplumber python-multipart
uvicorn app:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

## Future Improvements
- Better UI
- Tailwind CSS
- NLP using spaCy
- Missing Skills Detection
- Authentication
- PDF Report Generation
