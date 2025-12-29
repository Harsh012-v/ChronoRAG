
import asyncio
import os
from app.services.rag import rag_engine
from loguru import logger

async def test_rag():
    print("Testing RAG Engine...")
    
    # Check if API Key is set
    groq_key = os.getenv("GROQ_API_KEY")
    print(f"GROQ_API_KEY present: {bool(groq_key)}")
    if groq_key:
        print(f"Key starts with: {groq_key[:5]}...")

    query = "What is the latest news?"
    print(f"Sending query: '{query}'")
    
    try:
        # Call the get_answer method directly
        result = await rag_engine.get_answer(query)
        print("\n--- Result Received ---")
        print(f"Answer: {result.get('answer')[:100]}...")
        print(f"Sources: {len(result.get('sources', []))}")
    except Exception as e:
        print(f"\n❌ Error during RAG execution: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(test_rag())
