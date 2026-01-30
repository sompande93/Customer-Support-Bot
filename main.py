from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import uvicorn
import os

# Load env vars before importing graph/agents
load_dotenv()

from graph import app as chat_bot
import json
import datetime

# Ensure data directory exists
os.makedirs("data", exist_ok=True)

def log_escalation(query, response):
    log_file = "data/escalations.log"
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] QUERY: {query} | ESCALATED: True\n")

app = FastAPI(title="Tech Gear Support Bot")

# Model for API Request
class ChatRequest(BaseModel):
    message: str

# Serve Static Files (Frontend)
# We mock this directory if it doesn't exist to avoid startup errors, but we created it.
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_root():
    return {"message": "Welcome to Tech Gear Support API. Go to /static/index.html to chat."}

@app.post("/ingest")
async def ingest_endpoint(request: Request):
    try:
        data = await request.json()
        with open("data/sample_data.json", "w") as f:
            json.dump(data, f, indent=2)
        
        # Trigger ingestion script (we import it locally to avoid circular imports if any)
        from rag.ingestion import ingest_data
        ingest_data()
        
        return {"status": "success", "message": f"Ingested {len(data)} items into ChromaDB."}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        user_message = request.message
        print(f"Received message: {user_message}")
        
        # Invoke LangGraph
        initial_state = {"messages": [HumanMessage(content=user_message)]}
        result = chat_bot.invoke(initial_state)
        
        # Extract bot response
        bot_response = result['messages'][-1].content
        agent_name = result.get('triggered_agent', 'AI Assistant')
        
        # Log if escalation message is detected
        if "human agent" in bot_response.lower():
            log_escalation(user_message, bot_response)
        
        return {
            "response": bot_response,
            "agent": agent_name
        }
    except Exception as e:
        print(f"Error processing request: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)
