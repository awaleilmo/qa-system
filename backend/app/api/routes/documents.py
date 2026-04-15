from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.ingestion import IngestionService
import json

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = ""
    if file.filename.endswith(".txt"):
        content = (await file.read()).decode("utf-8")
    elif file.filename.endswith(".json"):
        raw_data = json.loads(await file.read())
        content = json.dumps(raw_data)
    else:
        raise HTTPException(status_code=400, detail="Only .txt and .json files are supported")
    
    document = IngestionService.process_and_store(db, file.filename, content)
    return {"message": "File uploaded and processed successfully", "document_id": document.id}
    
