import json
import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, FileResponse
from pydantic import BaseModel
import uvicorn
from joker_agent import JokerChatbot

API_KEY = os.getenv("OPENAI_API_KEY", "")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

app = FastAPI(title="Joker Chatbot API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

joker_bot = JokerChatbot(API_KEY, BASE_URL, MODEL_NAME)
class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default"


class ChatResponse(BaseModel):
    response: str
    thread_id: str


@app.get("/")
async def read_root():
    html_file = Path(__file__).parent / "index.html"
    if html_file.exists():
        return FileResponse(html_file)
    return {"message": "Joker Chatbot API"}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = joker_bot.chat(request.message, request.thread_id)
        return ChatResponse(response=response, thread_id=request.thread_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/chat/stream")
async def chat_stream(request: ChatRequest):
    try:
        async def generate():
            buffer = ""
            for chunk in joker_bot.stream_chat(request.message, request.thread_id):
                if chunk and chunk != buffer:
                    new_content = chunk[len(buffer):]
                    buffer = chunk
                    yield f"data: {json.dumps({'content': new_content})}\n\n"
        return StreamingResponse(generate(), media_type="text/event-stream")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "message": "Why so serious?"}


if __name__ == "__main__":
    print("🃏 Starting Joker Chatbot Server...")
    port = int(os.environ.get("PORT", "8000"))
    print(f"🌐 Server will be available at: http://localhost:{port}")
    print("=" * 60)
    uvicorn.run(app, host="0.0.0.0", port=port)
