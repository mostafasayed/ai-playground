from typing import Literal, Optional

from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)

class ChatResponse(BaseModel):
    request_id: str
    response: str
    model: str
    latency_ms: int

class ExtractTaskRequest(BaseModel):
    message: str = Field(..., min_length=1)

class ExtractedTask(BaseModel):
    title: str
    due_date: Optional[str] = None
    time: Optional[str] = None
    priority: Literal["low", "medium", "high"] = "medium"