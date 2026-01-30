from fastapi import APIRouter, UploadFile, File
import os
from services.transcriber import transcribe_file
from services.vector_store import add_document

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    extracted_text = transcribe_file(file_path)

    if extracted_text:
        add_document(extracted_text)

    return {
        "filename": file.filename,
        "message": "File uploaded successfully",
        "text_preview": extracted_text[:300]
    }
