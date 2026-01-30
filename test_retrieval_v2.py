from rag.retrieval import retrieve_context
import json
import os

def test():
    test_queries = [
        "what is your return poilicy?",
        "give me a list of all your products",
        "do you sell smartwatches?",
        "tell me about powerbank ultra"
    ]
    
    for query in test_queries:
        print(f"\nQUERY: {query}")
        context = retrieve_context(query)
        if context:
            print(f"RESULT FOUND (length: {len(context)})")
            print(context[:200] + "...")
        else:
            print("RESULT NOT FOUND")

if __name__ == "__main__":
    test()
