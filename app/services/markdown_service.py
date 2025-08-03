import pdfplumber
import re

def markdown_resume(file_path: str):
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    clean_text = re.sub(r'\s+', ' ', text)
    return clean_text.strip()
