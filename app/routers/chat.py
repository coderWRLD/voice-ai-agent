from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest
from app.services.openai_service import (
    generate_response,
    AIServiceUnavailableError,
)

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        ai_response = generate_response(request.message)

        return {"response": ai_response}
    except AIServiceUnavailableError:
        raise HTTPException(
            status_code=503, detail="AI service is temporarily unavailable"
        )
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
