# Tech Gear Electronics - AI Customer Support Chatbot

A production-grade **Pure RAG-based** Customer Support Chatbot designed for Tech Gear Electronics. This system utilizes **LangGraph** for Multi-Agent Orchestration to handle complex customer queries with high precision and transparency.

## ✨ Key Features

- **Pure RAG Pipeline**: Strictly relies on vector embeddings (ChromaDB) for context retrieval, ensuring accurate and grounded responses.
- **Multi-Agent Orchestration**: Specialized agents for Product, Support, and General inquiries, coordinated via LangGraph.
- **Agent Identification**: Every response clearly identifies the responding agent (e.g., `Product Specialist`) for user transparency.
- **Premium UI**: A modern, responsive chat interface featuring glassmorphism, smooth animations, and Inter typography.
- **Escalation Logging**: Automatically logs queries requiring human intervention to `data/escalations.log`.
- **Clean Response Formatting**: AI-generated responses are sanitized to remove excessive markdown/asterisks for a professional appearance.

## 🏗️ Architecture & Design

### Design Flow
The system follows a structured agentic workflow:
1. **Classifier**: Determines the query intent.
2. **Specialist Agents**: Retrieve context from the vector store and generate grounded responses.
3. **Escalation Node**: Triggered if the RAG context is insufficient, offering a human handoff.

### Flow Diagram
```mermaid
graph TD
    User([User Input]) --> API[FastAPI /chat]
    API --> Graph[[LangGraph Orchestrator]]
    
    Graph --> Classifier{Classifier Agent}
    
    Classifier -- "Product" --> Product[Product Specialist Agent]
    Classifier -- "Return/Support" --> Support[Customer Support Agent]
    Classifier -- "General" --> General[General Assistant Agent]

    subgraph "Pure RAG System"
        direction TB
        Product & Support --> RAG[Vector Retrieval]
        RAG --> DB[(ChromaDB)]
    end

    Product & Support & General --> Response[Generate Response]
    
    Response -- "If Info Missing" --> Escalated{Offer Human?}
    Escalated -- Yes --> Log[Log to escalations.log]
    Escalated -- No --> End([Display in Premium UI])
```

## 🛠️ Tech Stack
- **LLM**: Google Gemini 3 Flash
- **Embeddings**: Google Generative AI (`text-embedding-004`)
- **Database**: ChromaDB (Vector Store)
- **Orchestration**: LangGraph, LangChain
- **Backend**: FastAPI (Python)
- **Frontend**: Vanilla HTML/CSS/JS (Glassmorphism Design)

## 🚀 Getting Started

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Environment Setup
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_api_key_here
```

### 3. Data Ingestion
Populate the vector store before running:
```bash
python3 rag/ingestion.py
```

### 4. Run the Application
```bash
python3 main.py
```
The application will be available at: `http://localhost:9000/static/index.html`

## 📋 Project Structure
- `agents/`: logic for specialist agents (Product, Support, Classifier).
- `rag/`: Ingestion and retrieval logic for the Vector Store.
- `data/`: Sample data and escalation logs.
- `static/index.html`: Premium chat interface.
- `graph.py`: LangGraph workflow definition.
- `main.py`: FastAPI server configuration.
