# main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pdf_processing import actual_pdf_processing_function

app = FastAPI(title="TopIT Layout Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "ok", "service": "layout-parser"}

@app.post("/parse")
async def parse_pdf(
    file: UploadFile = File(...),
    course_name: str = "Untitled Course"
):
    file_content = await file.read()

    result = await actual_pdf_processing_function(
        file_content=file_content,
        course_name=course_name,
        filename=file.filename
    )

    return result
