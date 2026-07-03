from fastapi import APIRouter, UploadFile, File, Form
from pydantic import BaseModel
from pypdf import PdfReader
from app.resume import (
    resume_tailor
)



router = APIRouter()

@router.post("/resume/generate")
def resume_generator(
    resume: UploadFile = File(),
    JD: str = Form()
):
    reader = PdfReader(resume.file)
    text = "\n".join(p.extract_text() for p in reader.pages)

    resume_tailor(text,JD)
