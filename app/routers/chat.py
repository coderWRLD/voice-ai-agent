from fastapi import APIRouter

from app.schemas.chat import ChatRequest
from app.services.openai_service import generate_response

router = APIRouter()


@router.post("/chat")

def chat(request: ChatRequest):

    ai_response = generate_response(request.message)

    return {

        "response": ai_response

    }