import uuid
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException

router = APIRouter(tags=["upload"])

STORAGE = Path("/app/storage/uploads")


@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="CSV 파일만 허용됩니다")

    content = await file.read()
    file_id = str(uuid.uuid4())
    STORAGE.mkdir(parents=True, exist_ok=True)
    (STORAGE / f"{file_id}.csv").write_bytes(content)

    return {"file_id": file_id, "filename": file.filename}
