import os
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Import our new Orchestrator
from app.agents.orchestrator import InterstellarOrchestrator

load_dotenv()

app = FastAPI(
    title="Interstellar Reasoning Agent API",
    description="Backend engine for our multi-step autonomous hackathon project",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AgentRequest(BaseModel):
    user_input: str
    session_id: str

@app.get("/")
def home():
    return {"status": "online", "message": "The Reasoning Engine is fueled and ready."}

@app.post("/api/agent/run")
async def run_agent(request: AgentRequest):
    try:
        # Initialize the orchestrator with the incoming session ID
        orchestrator = InterstellarOrchestrator(session_id=request.session_id)
        
        # Execute the multi-step chain asynchronously
        result = await orchestrator.run_reasoning_chain(topic=request.user_input)
        
        return {
            "session_id": request.session_id,
            "status": "success",
            "thought_logs": result["thought_logs"],
            "agent_response": result["final_response"]
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
