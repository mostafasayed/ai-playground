import json
from openai import AsyncOpenAI
from app.config import settings
from app.models import ExtractedTask

client = AsyncOpenAI(api_key=settings.openai_api_key)

async def generate_chat_response(message: str) -> str:
    response = await client.responses.create(
        model=settings.openai_model,
        input=[
            {
                "role": "system",
                "content": "You are a helpful AI engineering mentor. Answer clearly and practically.",
            },
            {
                "role": "user",
                "content": message,
            },
        ],
    )
    return response.output_text


async def extract_task(message: str) -> ExtractedTask:
    response = await client.responses.create(
        model=settings.openai_model,
        input=[
            {
                "role": "system",
                "content": (
                    "Extract a task from the user's message. "
                    "Return only valid JSON matching this schema: "
                    "{title: string, due_date: string|null, time: string|null, priority: low|medium|high}"
                ),
            },
            {
                "role": "user",
                "content": message,
            },
        ],
    )
    data = json.loads(response.output_text)
    return ExtractedTask(**data)

async def stream_chat_response(message: str):
    stream = await client.responses.create(
        model=settings.openai_model,
        input=[
            {
                "role": "system",
                "content": "You are a helpful AI engineering mentor. Answer clearly and practically.",
            },
            {
                "role": "user",
                "content": message,
            },
        ],
        stream=True,
    )

    async for event in stream:
        if event.type == "response.output_text.delta":
            yield event.delta