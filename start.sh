#!/usr/bin/env bash
set -euo pipefail

export PORT="${SERVER_PORT:-${PORT:-8000}}"
mkdir -p data tmp

if [ ! -f .env ] && [ -f .env.example ]; then
  echo "[JOEL XMD] Creating .env from .env.example"
  cp .env.example .env
fi

if ! python3 -c "import neonize" >/dev/null 2>&1; then
  echo "[JOEL XMD] Installing Python dependencies..."
  python3 -m pip install --upgrade pip
  python3 -m pip install -r requirements.txt
fi

exec python3 main.py
