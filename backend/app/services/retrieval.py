from sqlalchemy.orm import Session
from app.models.document import DocumentChunk, Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as nx_pydot

class RetrievalService:
    @staticmethod
    def get_relevant_chunks(db: Session, query: str, top_k: int = 3):
        chunks = db.query(DocumentChunk).all()
        if not chunks:
            return []
        
        chunk_texts = [chunk.content for chunk in chunks]
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(chunk_texts)
        query_vector = vectorizer.transform([query])
        cosine_sim = cosine_similarity(query_vector, tfidf_matrix).flatten()
        relevant_indices = cosine_sim.argsort()[-top_k:][::-1]
        
        result = []
        for idx in relevant_indices:
            chunk = chunks[idx]
            result.append({
                "content": chunk.content,
                "filename": chunk.document.filename,
                "score": float(cosine_sim[idx])
            })
        return result