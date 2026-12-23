# voice-ai-agent

A small FastAPI service that wraps the OpenAI Responses API behind a `/chat` endpoint. It is the text backend for a voice agent I started in August 2026; the speech layer is not implemented yet.

## What is here

- `POST /chat`: sends a message to the model and returns the reply
- `GET /health`: service status
- Settings from environment variables (`pydantic-settings`), with request timeout and retry limits
- Error handling: timeouts and upstream 5xx errors are returned as `503`, other failures as `500`, and each is logged

## Not here yet

- Speech-to-text and text-to-speech (ElevenLabs)
- Real-time audio transport (LiveKit)
- Tests

## Run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then add your own OPENAI_API_KEY
uvicorn app.main:app --reload
```

```bash
curl -X POST localhost:8000/chat -H 'Content-Type: application/json' -d '{"message":"Hello"}'
```
