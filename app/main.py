from fastapi import FastAPI
from app.routers import resume_router

app = FastAPI(title="Resume Parser API")

app.include_router(resume_router.router)

@app.get("/")
def root():
    return {"message": "Resume Parser API is running"}
