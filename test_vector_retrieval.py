import os
from rag.retrieval import retrieve_context
from dotenv import load_dotenv

load_dotenv()

def test_rag():
    test_queries = [
        "what is your return policy?",
        "give me a list of all your products",
        "do you sell smartwatches?",
        "tell me about SmartWatch Pro X"
    ]
    
    for query in test_queries:
        print(f"\nQUERY: {query}")
        context = retrieve_context(query)
        if context:
            print(f"RESULT FOUND (length: {len(context)})")
            print(context[:300] + "...")
        else:
            print("RESULT NOT FOUND")

if __name__ == "__main__":
    test_rag()
