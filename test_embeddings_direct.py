import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

try:
    print("Testing embedding...")
    result = genai.embed_content(
        model="models/text-embedding-004",
        content="Hello world",
        task_type="retrieval_document"
    )
    print("Embedding successful!")
    print(f"Vector length: {len(result['embedding'])}")
except Exception as e:
    print(f"Embedding failed: {e}")
