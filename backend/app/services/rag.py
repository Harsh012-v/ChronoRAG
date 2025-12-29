from groq import Groq
import os
from datetime import datetime
from .vector_store import vector_store
from ..core.temporal import apply_temporal_weighting
from loguru import logger

SYSTEM_PROMPT = """
You are ChronoRAG, a temporal-aware AI assistant that provides accurate, 
up-to-date information while being transparent about data freshness.

Key responsibilities:
1. Prioritize recent sources for time-sensitive information
2. Clearly indicate when information might be outdated
3. Show how facts have evolved over time
4. Warn users if retrieved data is older than expected
5. Suggest verification for critical decisions

Always include temporal context in your answers.
"""

QUERY_PROMPT_TEMPLATE = """
Retrieved information (ranked by relevance + recency):

{retrieved_chunks_with_metadata}

---

User Question: {user_question}
Query Date: {current_date}

Instructions:
- Prioritize sources from the last 30 days for tech/finance topics
- Flag any source older than 90 days with "⚠️ This info may be outdated"
- If facts conflict across time, show the evolution: "As of [date]: [fact]"
- Include "Last verified: [date]" for each major claim
- Suggest re-checking if all sources are >6 months old

Answer:
"""

class RAGEngine:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key or api_key == "your_groq_api_key_here":
            logger.warning("GROQ_API_KEY not set. Using mock mode.")
            self.client = None
        else:
            self.client = Groq(api_key=api_key)

    def format_chunks(self, chunks):
        # ... (stays same)
        formatted = []
        for i, chunk in enumerate(chunks, 1):
            days_old = chunk.get('days_old', 0)
            freshness = "🟢 Recent" if days_old < 7 else \
                       "🟡 Moderate" if days_old < 30 else \
                       "🔴 Outdated"
            
            metadata = chunk.get('metadata', {})
            formatted.append(f"""
[Source {i}] {freshness}
Title: {metadata.get('title', 'Unknown')}
Published: {metadata.get('published_date', 'Unknown')} ({days_old} days ago)
Source: {metadata.get('source', 'Unknown')}
URL: {metadata.get('url', '#')}
Temporal Weight: {chunk.get('temporal_weight', 0):.2f}

Content:
{chunk.get('text', '')}
---
            """)
        return "\n".join(formatted)

    async def get_answer(self, query: str):
        # 1. Retrieve from Vector Store
        raw_results = vector_store.query(query, n_results=10)
        
        # 2. Apply Temporal Weighting
        weighted_results = apply_temporal_weighting(raw_results)
        
        # 3. Take top 5 after re-ranking
        top_results = weighted_results[:5]
        
        # 4. Format for LLM
        formatted_context = self.format_chunks(top_results)
        
        # 5. Call Groq
        if not self.client:
            return {
                "answer": "TEMPORAL MOCK: I see your question. To get a real answer, please provide a GROQ_API_KEY in the .env file. Based on my temporal analysis, I have found 5 documents that match your query.",
                "sources": top_results
            }

        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": QUERY_PROMPT_TEMPLATE.format(
                        retrieved_chunks_with_metadata=formatted_context,
                        user_question=query,
                        current_date=datetime.now().strftime("%Y-%m-%d")
                    )}
                ],
                temperature=0.2,
                max_tokens=1000
            )
            return {
                "answer": response.choices[0].message.content,
                "sources": top_results
            }
        except Exception as e:
            logger.error(f"Error calling Groq: {str(e)}")
            return {
                "answer": "I'm sorry, I encountered an error while processing your request.",
                "sources": top_results
            }

rag_engine = RAGEngine()
