import asyncio
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.rag import rag_engine
from loguru import logger

async def test_query():
    print("Testing RAG query...")
    print(f"GROQ_API_KEY set: {bool(os.getenv('GROQ_API_KEY'))}")
    
    try:
        result = await rag_engine.get_answer("What is AI?")
        print(f"\n✅ Success!")
        print(f"Answer: {result['answer'][:200]}...")
        print(f"Sources: {len(result['sources'])}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(test_query())
