
import sys
print("Starting debug script...")
try:
    print("Importing os...")
    import os
    print("Importing asyncio...")
    import asyncio
    
    print("Importing vector_store... (This often initializes ChromaDB)")
    from app.services.vector_store import vector_store
    print("✅ vector_store imported.")

    print("Importing rag_engine...")
    from app.services.rag import rag_engine
    print("✅ rag_engine imported.")

except Exception as e:
    print(f"❌ Import failed: {e}")
    sys.exit(1)

async def test_rag():
    print("Entering async test function...")
    query = "Hello"
    print("Calling rag_engine.get_answer...")
    try:
        # TIMEOUT protection
        result = await asyncio.wait_for(rag_engine.get_answer(query), timeout=10.0)
        print("Result received!")
    except asyncio.TimeoutError:
        print("❌ call timed out!")
    except Exception as e:
        print(f"❌ call failed: {e}")

if __name__ == "__main__":
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(test_rag())
