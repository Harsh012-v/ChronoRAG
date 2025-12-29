import os
from typing import List, Dict, Any
from loguru import logger

class VectorStore:
    """Mock Vector Store - returns empty results for MVP testing"""
    def __init__(self):
        logger.warning("Using MOCK Vector Store (ChromaDB disabled due to Windows compatibility)")
        self._documents = []
        
    def add_documents(self, documents: List[str], metadatas: List[Dict[str, Any]], ids: List[str]):
        """Store documents in memory"""
        logger.info(f"Mock: Adding {len(documents)} documents")
        for i, doc in enumerate(documents):
            self._documents.append({
                'id': ids[i],
                'text': doc,
                'metadata': metadatas[i]
            })

    def query(self, query_text: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Return most recent documents as mock results"""
        logger.info(f"Mock: Querying for '{query_text[:50]}...'")
        
        # Return the most recent documents
        results = self._documents[-n_results:] if self._documents else []
        
        formatted_results = []
        for i, doc in enumerate(results):
            formatted_results.append({
                'id': doc['id'],
                'score': 0.8 - (i * 0.1),  # Mock similarity scores
                'metadata': doc['metadata'],
                'text': doc['text']
            })
        
        return formatted_results

vector_store = VectorStore()
