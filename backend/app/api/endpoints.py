from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db.session import get_db
from ..services.rag import rag_engine
from ..services.scraper import fetch_rss_feeds
from pydantic import BaseModel

router = APIRouter()

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[dict]

@router.post("/query", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    result = await rag_engine.get_answer(request.query)
    return result

@router.post("/sources/refresh")
async def refresh_sources(db: Session = Depends(get_db)):
    fetch_rss_feeds(db)
    return {"message": "RSS refresh triggered"}

# Add more endpoints as needed
