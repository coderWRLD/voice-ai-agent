from fastapi import FastAPI
from app.routers import chat,health

app = FastAPI(
title="Voice AI Agent API",
version="0.1.0",

)

app.include_router(chat.router)
app.include_router(health.router)