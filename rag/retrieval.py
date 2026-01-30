from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os

persist_directory = "./chroma_db"

def get_retriever():
    if not os.path.exists(persist_directory):
        print("Warning: ChromaDB directory 'chroma_db' not found. Retrieval may fail.")
        
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
    
    vector_store = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings,
        collection_name="techgear_support"
    )
    
    return vector_store.as_retriever(search_kwargs={"k": 2})

def retrieve_context(query: str) -> str:
    """Retrieve relevant context strings from the vector store."""
    # 1. Try Vector Search
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        retriever = get_retriever()
        # Access the underlying vectorstore from the retriever
        results = retriever.vectorstore.similarity_search(query, k=2)
        if results:
            return "\n".join([doc.page_content for doc in results])
    except Exception as e:
        print(f"Vector search skipped/failed: {e}")

    return "" # Return empty string if vector search fails
