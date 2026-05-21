import asyncio
from collections.abc import Callable, Awaitable
from typing import TypeVar

T = TypeVar("T")

async def with_retry(
    fn: Callable[[], Awaitable[T]],
    retries: int = 2,
    delay_seconds: float = 0.5
):
    last_error: Exception | None = None

    for attempt in range(retries + 1):
        try:
            return await fn()
        except Exception as exc:
            last_error = exc
            if attempt == retries:
                break
            await asyncio.sleep(delay_seconds * (2 ** attempt))

    raise last_error or RuntimeError("Unknown retry error")