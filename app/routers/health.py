from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health():
    return {
        "status" : "ok",
        "service" : "Voice AI Agent",
        "version": "0.1.0"
            }



