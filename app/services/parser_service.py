import pdfplumber
import re

def parse_resume(file_path: str):
    # Baca PDF
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    
    # Contoh ekstraksi sederhana (regex)
    name = re.search(r"Nama[:\s]*(.*)", text, re.IGNORECASE)
    email = re.search(r"[\w\.-]+@[\w\.-]+", text)
    phone = re.search(r"(?:\+62|0)\d{8,15}", text)

    # Format JSON sesuai template kamu
    result = {
        "full_name": name.group(1).strip() if name else "",
        "email": email.group(0) if email else "",
        "phone": phone.group(0) if phone else "",
        "skills": [],
        "education": [],
        "work_experience": []
    }
    return result
