from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.retrieval import RetrievalService
from app.services.answer_builder import AnswerBuilder
from app.services.cache import cache_service
from pydantic import BaseModel

router = APIRouter()

class QueryRequest(BaseModel):
    question: str

@router.post("/ask")
async def ask_question(request: QueryRequest, db: Session = Depends(get_db)):
    if not request.question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    cache_key = f"query:{request.question.lower().strip()}"
    cached_answer = cache_service.get_cache(cache_key)
    if cached_answer:
        return {**cached_answer, "cached": True}
    
    relevant_chunks = RetrievalService.get_relevant_chunks(db, request.question)
    answer_data = AnswerBuilder.construct_answer(request.question, relevant_chunks)
    
    cache_service.set_cache(cache_key, answer_data)
    return {**answer_data, "cached": False} 
    
    