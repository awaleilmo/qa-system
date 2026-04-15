from pydantic import BaseModel
from datetime import datetime
from typing import List

class DocumentChunkBase(BaseModel):
    content: str
    chunk_index: int

class DocumentChunk(DocumentChunkBase):
    id: int
    document_id: int

    class Config:
        from_attributes = True

class DocumentBase(BaseModel):
    filename: str
    
class DocumentCreate(DocumentBase):
    pass

class Document(DocumentBase):
    id: int
    upload_date: datetime
    
    class Config:
        from_attributes = True

class QueryRequest(BaseModel):
    query: str
    answer: str
    source_documents: List[str]
    relevant_chunks: List[str]