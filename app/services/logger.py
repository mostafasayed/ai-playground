import json
import time
from typing import Any

def now_ms() -> int:
    return int(time.time() * 1_000)

def log_event(event: str, data: dict[str, Any]) -> None:
    print(json.dumps({
        "event": event,
        **data
    }, ensure_ascii=False))
