from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services import parser_service, markdown_service
from app.config.database import SessionLocal
from app.models.resume_model import Resume
import os

router = APIRouter(prefix="/resume", tags=["Resume"])

UPLOAD_DIR = "uploads"

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    # Validasi hanya PDF
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    # Simpan file
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    
    # Parsing PDF ke JSON
    parsed_data = parser_service.parse_resume(file_path)
    text = markdown_service.markdown_resume(file_path)
    
    resume_data = Resume(
    full_name=parsed_data["full_name"],
    email=parsed_data["email"],
    phone=parsed_data["phone"],
    skills=",".join(parsed_data["skills"]),
    education_json=parsed_data["education"],
    work_json=parsed_data["work_experience"],
    raw_text=text,  # dari hasil ekstraksi PDF
    file_path=file_path
    )
    
    db = SessionLocal()
    db.add(resume_data)
    db.commit()
    db.close()
    return text
