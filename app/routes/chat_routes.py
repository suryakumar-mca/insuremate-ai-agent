from uuid import uuid4

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agent.agent import run_agent
from app.services.conversation_service import (
    get_conversation,
    save_conversation
)

router = APIRouter(prefix="/chat", tags=["AI Agent"])


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    session_id: str | None = None


@router.post("/")
def chat(request: ChatRequest):

    try:
        # Reuse an existing session or create a new one.
        session_id = request.session_id or str(uuid4())

        # Retrieve previous conversation messages.
        conversation_history = get_conversation(session_id)

        # Run the AI agent with conversation context.
        result = run_agent(
            request.message,
            conversation_history
        )

        # Save the updated conversation.
        save_conversation(
            session_id,
            result["conversation_history"]
        )

        return {
            "success": True,
            "session_id": session_id,
            "data": {
                "response": result["response"],
                "tool_execution_history": result["tool_execution_history"]
            }
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process your request"
        )