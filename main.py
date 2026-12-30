"""JOEL XMD — Python Multi-Device WhatsApp Bot.

Upstream reference: https://github.com/joeljamestech2/JOEL-MD
Runtime: Neonize (whatsmeow Python binding)
"""
from __future__ import annotations

import os
import signal
import sys

from neonize.client import NewClient
from neonize.events import CallOfferEv, ConnectedEv, MessageEv, PairStatusEv, event

from config import settings
from handlers.anti_features import inspect_incoming
from handlers.auto_status import handle_status_broadcast
from handlers.plugin_loader import registry
from keep_alive import start_keep_alive
from session import restore_session_if_needed
from utils.helpers import extract_text, is_status_broadcast, sender_number


def create_client() -> NewClient:
    session_file = restore_session_if_needed()
    client = NewClient(str(session_file))

    @client.event(ConnectedEv)
    def on_connected(_client: NewClient, _ev: ConnectedEv):
        print(f"[{settings.bot_name}] Connected to WhatsApp Multi-Device.")
        print(f"[{settings.bot_name}] Mode: {settings.mode} | Prefix: {settings.prefix} | Auto Status View: {settings.auto_status.enabled}")

    @client.event(PairStatusEv)
    def on_pair(_client: NewClient, ev: PairStatusEv):
        print(f"[{settings.bot_name}] Paired as {ev.ID.User}")

    @client.event(CallOfferEv)
    def on_call(_client: NewClient, ev: CallOfferEv):
        if settings.anti.anti_call:
            try:
                _client.reject_call(ev.CallCreator, ev.CallID)
                print(f"[anti-call] Rejected incoming call from {ev.CallCreator.User}")
            except Exception as exc:
                print(f"[anti-call] Reject failed: {exc}")

    @client.event(MessageEv)
    def on_message(_client: NewClient, message: MessageEv):
        # 1. Handle WhatsApp Status Broadcasts (Auto Status View)
        if is_status_broadcast(message):
            handle_status_broadcast(_client, message)
            return

        # 2. Run protection middleware (anti-link, anti-spam, bad words)
        if inspect_incoming(_client, message):
            return

        # 3. Parse prefix command
        text = extract_text(message)
        if not text or not text.startswith(settings.prefix):
            return

        parts = text[len(settings.prefix):].strip().split()
        if not parts:
            return
        cmd_name, args = parts[0], parts[1:]
        user = sender_number(message)

        try:
            registry.dispatch(_client, message, cmd_name, args, user)
        except Exception as exc:
            print(f"[command:{cmd_name}] Error: {exc}")
            _client.reply_message(f"Command failed: {exc}", message)

    return client


def main() -> None:
    start_keep_alive()
    registry.load_all()
    client = create_client()

    def _shutdown(*_args):
        print(f"\n[{settings.bot_name}] Shutting down cleanly...")
        event.set()
        sys.exit(0)

    signal.signal(signal.SIGINT, _shutdown)
    signal.signal(signal.SIGTERM, _shutdown)

    if settings.pairing_method == "pairing_code" and not settings.session_path.exists():
        phone = settings.pairing_phone or settings.owner_number
        print(f"[{settings.bot_name}] Requesting pairing code for +{phone}...")
        client.PairPhone(phone, show_push_notification=True)
    else:
        print(f"[{settings.bot_name}] Connecting (pairing method: {settings.pairing_method})...")

    client.connect()


if __name__ == "__main__":
    main()
