#!/usr/bin/env bash
set -euo pipefail

echo "==> Setting up JOEL XMD on Termux..."
pkg update -y && pkg upgrade -y
pkg install -y python ffmpeg git clang libffi openssl curl

pip install --upgrade pip
pip install -r requirements.txt

mkdir -p data tmp
if [ ! -f .env ] && [ -f .env.example ]; then
  cp .env.example .env
  echo "==> Created .env — edit OWNER_NUMBER before running."
fi

chmod +x start.sh
echo "==> Done! Run: termux-wake-lock && bash start.sh"
