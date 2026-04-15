from sqlalchemy.orm import Session
from app.models.document import Document, DocumentChunk
from app.services.processor import TextProcessor
import logging

class IngestionService:
    @staticmethod
    def process_and_store(db: Session, filename: str, content: str):
        try:
            cleaned_content = TextProcessor.clean_text(content)
            chunks_text = TextProcessor.create_chunks(cleaned_content)

            db_doc = Document(filename=filename)
            db.add(db_doc)
            db.commit()
            db.refresh(db_doc)

            for idx, text in enumerate(chunks_text):
                chunk = DocumentChunk(
                    document_id=db_doc.id,
                    content=text,
                    chunk_index=idx
                )
                db.add(chunk)
            
            db.commit()
            return db_doc
        except Exception as e:
            db.rollback()
            logging.error(f"Error processing and storing document: {str(e)}") 
            raise e