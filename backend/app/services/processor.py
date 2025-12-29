from sqlalchemy.orm import Session
from ..db.models import Article, Fact
from .vector_store import vector_store
from .fact_extraction import fact_extractor
from loguru import logger
import uuid

def process_new_articles(db: Session):
    """Find articles that haven't been indexed and process them"""
    # For MVP, we'll just look for articles not in the vector store
    # A more robust way would be a 'indexed' flag in the Article table
    articles = db.query(Article).all()
    
    for article in articles:
        # Check if already processed (simplified for now)
        logger.info(f"Processing article: {article.title}")
        
        # 1. Chunk content (simple splitting for now)
        chunks = chunk_text(article.content)
        
        # 2. Add to Vector Store
        metadatas = [{
            "article_id": str(article.id),
            "url": article.url,
            "title": article.title,
            "source": article.source,
            "published_date": article.published_date.isoformat(),
            "content_type": article.content_type,
            "decay_function": article.decay_function
        } for _ in chunks]
        
        ids = [f"{article.id}_chunk_{i}" for i in range(len(chunks))]
        
        try:
            vector_store.add_documents(chunks, metadatas, ids)
            logger.info(f"Indexed {len(chunks)} chunks for article {article.id}")
        except Exception as e:
            logger.error(f"Error indexing article {article.id}: {str(e)}")

        # 3. Extract Facts
        # facts = fact_extractor.extract_facts(article.id, article.content)
        # for fact in facts:
        #     db.add(fact)
        # db.commit()

def chunk_text(text: str, chunk_size: int = 500) -> list[str]:
    """Simple text chunking"""
    if not text: return []
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks
