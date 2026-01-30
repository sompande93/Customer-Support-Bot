import os
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

# Define persistence directory
PERSIST_DIRECTORY = "./chroma_db"

import json

def ingest_data():
    # Load raw data
    file_path = "data/sample_data.json"
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    with open(file_path, "r") as f:
        data = json.load(f)

    documents = []
    for item in data:
        if item["type"] == "product":
            content = f"Product: {item['name']}\nPrice: {item['price']}\nFeatures: {', '.join(item['features'])}\nWarranty: {item['warranty']}"
        else:
            content = f"{item.get('category', 'Info')}: {item.get('content', '')}"
        
        documents.append(Document(page_content=content.strip(), metadata={"source": "sample_data.json", "type": item["type"]}))

    print(f"Loaded {len(documents)} structured documents.")



    print("Initializing Embeddings...")
    embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")
    print("Embeddings initialized.")

    # store in Chroma
    print("Creating vector store in Chroma...")
    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=PERSIST_DIRECTORY,
        collection_name="techgear_support"
    )
    print("Vector store created.")
    
    print("Data ingested into ChromaDB successfully.")

if __name__ == "__main__":
    ingest_data()
