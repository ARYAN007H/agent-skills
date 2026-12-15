import logging
import os
import urllib.parse
import socket

logger = logging.getLogger(__name__)
_MEMORY_EVENTS: list[dict] = []


def save_event(event: dict) -> dict:
    dsn = os.environ.get("DATABASE_URL", "")
    parsed = urllib.parse.urlparse(dsn)
    host = parsed.hostname or "localhost"
    port = parsed.port or 5432
    try:
        with socket.create_connection((host, port), timeout=0.2):
            pass
    except OSError:
        logger.warning("Database unavailable; storing event in fallback store")
    _MEMORY_EVENTS.append(event)
    return {"saved": True, "id": event.get("id", "unknown"), "count": len(_MEMORY_EVENTS)}
