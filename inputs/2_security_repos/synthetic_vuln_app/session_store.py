"""Harmless synthetic module creating a circular import back to auth_service."""

from auth_service import verify_login  # noqa: F401

_SESSION_CACHE = {}


def save_session(username: str, role: str = "viewer") -> dict:
    _SESSION_CACHE[username] = {"role": role, "active": True}
    return {"ok": True, "user": username, "role": role}


def get_active_session(username: str) -> dict:
    return _SESSION_CACHE.get(username, {"active": False})

