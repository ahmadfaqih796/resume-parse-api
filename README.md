# Dokumentasi Instalasi dan Running Aplikasi FastAPI

Dokumentasi ini menjelaskan cara untuk menyiapkan dan menjalankan aplikasi FastAPI di lingkungan lokal menggunakan Uvicorn. Kami akan menjelaskan langkah-langkah instalasi di Windows atau Linux, serta cara mengaktifkan virtual environment dan menginstal dependensi.

## Persyaratan

Sebelum memulai, pastikan Anda telah menginstal:

- Python 3.7 atau yang lebih baru
- `pip` (Python package installer)

Jika belum menginstal Python, Anda dapat mengunduhnya dari [situs resmi Python](https://www.python.org/downloads/).

## Langkah-langkah Instalasi

1. Buka terminal (Command Prompt atau PowerShell) dan arahkan ke folder proyek Anda.

2. Jalankan perintah berikut untuk membuat virtual environment:

   ```bash
   <!-- windows -->
   py -m venv env

   <!-- linux -->
   python3 -m venv env
   ```

3. Setelah virtual environment dibuat, aktifkan dengan perintah:

   ```bash
   <!-- windows -->
   .\env\Scripts\activate

   <!-- linux -->
   source env/bin/activate
   ```

4. Menginstal Dependensi menggunakan pip

   ```bash
   pip install -r requirements.txt
   ```

5. Menjalankan Aplikasi FastAPI dengan Uvicorn

   ```bash
   uvicorn main:app --reload --port 9000
   ```

## Catatan

- jika belum punya uvicorn jalanin perintah ini :

  ```bash
   pip install uvicorn
   ```

- jika gagal instalasi requirements.txt bisa pakai cara ini :

  ```bash
   pip install pdfminer.six qdrant-client fastapi spacy fastembed sklearn gradio_client
   py -m spacy download en_core_web_sm
   ```