
import sys
print(f"Python: {sys.version}")
try:
    import fastapi
    print("FastAPI: OK")
except ImportError as e:
    print(f"FastAPI: FAIL {e}")

try:
    import chromadb
    print("ChromaDB: OK")
except ImportError as e:
    print(f"ChromaDB: FAIL {e}")

try:
    import spacy
    nlp = spacy.load("en_core_web_sm")
    print("Spacy Model: OK")
except Exception as e:
    print(f"Spacy: FAIL {e}")

try:
    from app.db.session import engine
    with engine.connect() as conn:
        print("DB Connection: OK")
except Exception as e:
    print(f"DB Connection: FAIL {e}")
