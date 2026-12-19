"""Harmless synthetic module demonstrating a circular import with session_store."""

from session_store import get_active_session, save_session  # noqa: F401
from config import FAKE_JWT_SECRET


def verify_login(username: str, token: str) -> dict:
    if not token or token == "guest":
        return {"ok": False, "user": username, "reason": "missing_token"}
    expected_prefix = FAKE_JWT_SECRET[:6]
    if token.startswith(expected_prefix):
        return save_session(username, role="analyst")
    return {"ok": False, "user": username, "reason": "invalid_signature"}

