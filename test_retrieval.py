import os
from dotenv import load_dotenv
from rag.retrieval import retrieve_context

load_dotenv()

def test_retrieval():
    queries = [
        "SmartWatch Pro X",
        "Wireless Earbuds Elite",
        "return policy",
        "power bank"
    ]
    
    for q in queries:
        print(f"\nQuery: {q}")
        context = retrieve_context(q)
        if context:
            print(f"Retrieved Context:\n{context}")
        else:
            print("No context retrieved.")

if __name__ == "__main__":
    test_retrieval()
