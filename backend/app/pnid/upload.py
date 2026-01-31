# backend/app/pnid/upload.py
from fastapi import APIRouter, UploadFile, File
from uuid import uuid4
import os
import shutil

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/upload")
async def upload_pnid(file: UploadFile = File(...)):
    pnid_id = uuid4().hex
    pnid_path = os.path.join(UPLOAD_DIR, pnid_id)

    os.makedirs(pnid_path, exist_ok=True)

    file_path = os.path.join(pnid_path, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "pnid_id": pnid_id,
        "filename": file.filename,
        "status": "uploaded"
    }
