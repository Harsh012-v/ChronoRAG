from dotenv import load_dotenv
load_dotenv()

import os
from groq import Groq

api_key = os.getenv("GROQ_API_KEY")
print(f"API Key loaded: {api_key[:20]}..." if api_key else "NO KEY")

try:
    client = Groq(api_key=api_key)
    print("✅ Groq client created successfully")
    
    response = client.chat.completions.create(
        model="llama-3.1-70b-versatile",
        messages=[
            {"role": "user", "content": "Say hello in one word"}
        ],
        temperature=0.2,
        max_tokens=10
    )
    
    print(f"✅ Response: {response.choices[0].message.content}")
    
except Exception as e:
    print(f"❌ Error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
