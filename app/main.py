import uuid
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

from app.config import settings
from app.models import ChatRequest, ChatResponse, ExtractTaskRequest, ExtractedTask
from app.services.llm_service import generate_chat_response, extract_task, stream_chat_response
from app.services.logger import now_ms, log_event
from app.services.retry import with_retry

app = FastAPI(
    title="AI Playground API",
    description="Practical AI engineering playground for LLM APIs, structured outputs, streaming, retries, and observability basics.",
    version="0.1.0",
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    request_id = str(uuid.uuid4())
    started_at = now_ms()

    response = await with_retry(
        lambda: generate_chat_response(payload.message),
        retries=2,
    )

    latency_ms = now_ms() - started_at

    log_event("ai.chat.completed", {
        "request_id": request_id,
        "model": settings.openai_model,
        "latency_ms": latency_ms,
        "input_length": len(payload.message),
        "output_length": len(response),
    })

    return ChatResponse(
        request_id=request_id,
        response=response,
        model=settings.openai_model,
        latency_ms=latency_ms,
    )

@app.post("/extract-task", response_model=ExtractedTask)
async def extract_task_endpoint(payload: ExtractTaskRequest):
    return await with_retry(
        lambda: extract_task(payload.message),
        retries=2,
    )

@app.post("/chat/stream")
async def chat_stream(payload: ChatRequest):
    return StreamingResponse(
        stream_chat_response(payload.message),
        media_type="text/plain",
    )

def run():
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )