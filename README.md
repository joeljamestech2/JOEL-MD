# JOEL XMD — Python WhatsApp Bot

Python Multi-Device WhatsApp bot ported from [https://github.com/joeljamestech2/JOEL-MD](https://github.com/joeljamestech2/JOEL-MD), powered by **Neonize** (whatsmeow Python binding).

## Key Features
- **Auto Status View** (`status@broadcast`): mark statuses read automatically with anti-ban delay jitter, emoji reaction rotation, optional owner DM saving, reply templates, and JID exclusion.
- **Maintained Plugin Architecture**: drop-in Python modules inside `plugins/` with hot enable/disable support.
- **Protection Suite**: anti-link (delete / warn / kick), anti-delete recovery, anti-view-once saver, anti-call auto-reject, anti-spam rate limiter, and bad-word filter.
- **Multi-Platform Deployment**: ready-to-use manifests for Heroku, Render, Railway, Koyeb, Fly.io, Docker, VPS/Ubuntu, Termux, Replit, and Bot Hosting Panels.
- **Base64 Session Restore**: export your SQLite session once for stateless cloud dynos.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set OWNER_NUMBER and PAIRING_PHONE
python main.py
```

### Linking Your WhatsApp Account
- **Pairing code** (default): check terminal logs for the 8-character code, then open WhatsApp -> Linked Devices -> Link with phone number.
- **QR code**: set `PAIRING_METHOD=qr` in `.env` and scan the terminal QR.

### Export Session for Cloud Hosts (Heroku / Koyeb / Render Free)
```bash
python session.py --export
```
Copy the printed string into `SESSION_DATA_B64` in your platform's environment variables.

## Deployment Targets Included
| Platform | Files |
| --- | --- |
| Heroku | `app.json`, `Procfile`, `runtime.txt` |
| Render | `render.yaml`, `Dockerfile` |
| Railway | `railway.toml`, `nixpacks.toml` |
| Koyeb | `koyeb.yaml`, `Dockerfile` |
| Fly.io | `fly.toml`, `Dockerfile` |
| Docker | `Dockerfile`, `docker-compose.yml` |
| VPS / Ubuntu | `vps_setup.sh` |
| Termux | `termux_setup.sh` |
| Replit | `.replit`, `replit.nix` |
| Panels (Katabump / Pterodactyl) | `start.sh` |
| GitHub Actions | `.github/workflows/ci.yml` |

## Enabled Plugins
- `plugins/core.py`
- `plugins/status.py`
- `plugins/group.py`
- `plugins/anti.py`
- `plugins/media.py`
- `plugins/downloader.py`
- `plugins/search.py`
- `plugins/fun.py`
- `plugins/owner.py`

---
Upstream reference: https://github.com/joeljamestech2/JOEL-MD
