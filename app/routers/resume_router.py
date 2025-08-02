from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.parser_service import parse_resume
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
    parsed_data = parse_resume(file_path)
    return parsed_data
