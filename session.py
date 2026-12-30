"""SQLite session persistence and base64 import/export helper."""
from __future__ import annotations

import base64
import sys
from pathlib import Path

from config import settings


def restore_session_if_needed() -> Path:
    """Restore session SQLite DB from SESSION_DATA_B64 when running on ephemeral hosts."""
    import os

    session_file = settings.session_path
    session_file.parent.mkdir(parents=True, exist_ok=True)
    b64_payload = os.getenv("SESSION_DATA_B64", "").strip()
    if b64_payload and not session_file.exists():
        raw = base64.b64decode(b64_payload)
        session_file.write_bytes(raw)
        print(f"[session] Restored session database to {session_file}")
    return session_file


def export_session_b64() -> str:
    session_file = settings.session_path
    if not session_file.exists():
        raise FileNotFoundError(f"No session file found at {session_file}. Pair the bot first.")
    return base64.b64encode(session_file.read_bytes()).decode("ascii")


if __name__ == "__main__":
    if "--export" in sys.argv:
        print(export_session_b64())
    else:
        print(f"Session path: {restore_session_if_needed()}")
