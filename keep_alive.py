"""Lightweight Flask health endpoint for Render, Koyeb, Railway, Fly, and Replit."""
from __future__ import annotations

import threading
import time
from flask import Flask, jsonify

from config import settings

START_TIME = time.time()
app = Flask(__name__)


@app.get("/")
def root():
    return jsonify(
        {
            "bot": settings.bot_name,
            "repo": settings.repo_url,
            "mode": settings.mode,
            "auto_status_view": settings.auto_status.enabled,
            "uptime_seconds": int(time.time() - START_TIME),
        }
    )


@app.get("/health")
def health():
    return jsonify({"status": "ok", "bot": settings.bot_name})


def start_keep_alive() -> None:
    if not settings.keep_alive:
        return

    def _run():
        app.run(host="0.0.0.0", port=settings.port, debug=False, use_reloader=False)

    thread = threading.Thread(target=_run, name="keep-alive-http", daemon=True)
    thread.start()
    print(f"[keep-alive] Listening on http://0.0.0.0:{settings.port}/health")
