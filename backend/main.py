from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from backend.utils import extract_text_from_pdf, analyze_resume

app = FastAPI(title="AI Resume Analyzer API")

class JDModel(BaseModel):
    job_description: str
    resume_text: str

@app.get("/")
def home():
    return {"message": "AI Resume Analyzer API is running"}

@app.post("/analyze")
def analyze(data: JDModel):
    if not data.resume_text.strip() or not data.job_description.strip():
        return {"error": "Resume and Job Description cannot be empty"}

    return analyze_resume(data.resume_text, data.job_description)

@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return {"error": "Only PDF files are supported"}

    text = extract_text_from_pdf(await file.read())
    return {"resume_text": text}