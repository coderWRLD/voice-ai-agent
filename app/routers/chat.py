from fastapi import APIRouter

from app.schemas.chat import ChatRequest

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):
    return {"response": f"Mesajını aldım: {request.message}!"}
