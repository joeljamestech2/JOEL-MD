"""Runtime configuration loader for JOEL XMD."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

from dotenv import load_dotenv

load_dotenv()


def _env_bool(key: str, default: bool) -> bool:
    raw = os.getenv(key)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _env_list(key: str, default: str = "") -> List[str]:
    raw = os.getenv(key, default)
    return [item.strip() for item in raw.split(",") if item.strip()]


@dataclass
class AutoStatusSettings:
    enabled: bool = _env_bool("AUTO_STATUS_VIEW", True)
    auto_react: bool = _env_bool("AUTO_STATUS_REACT", True)
    react_emojis: List[str] = field(
        default_factory=lambda: _env_list("AUTO_STATUS_EMOJIS", "🔥,💚,✨,👏,💯")
    )
    auto_reply: bool = _env_bool("AUTO_STATUS_REPLY", False)
    reply_message: str = os.getenv("AUTO_STATUS_REPLY_MSG", "Seen by {bot_name}")
    auto_save: bool = _env_bool("AUTO_STATUS_SAVE", True)
    min_delay_seconds: int = int(os.getenv("AUTO_STATUS_MIN_DELAY", "2"))
    max_delay_seconds: int = int(os.getenv("AUTO_STATUS_MAX_DELAY", "6"))
    exclude_jids: List[str] = field(
        default_factory=lambda: _env_list("AUTO_STATUS_EXCLUDE_JIDS", "")
    )
    only_contacts: bool = _env_bool("AUTO_STATUS_ONLY_CONTACTS", True)
    cooldown_minutes: int = int(os.getenv("AUTO_STATUS_COOLDOWN_MIN", "15"))


@dataclass
class AntiSettings:
    anti_link: bool = _env_bool("ANTI_LINK", True)
    anti_link_action: str = os.getenv("ANTI_LINK_ACTION", "warn")
    anti_link_max_warnings: int = int(os.getenv("ANTI_LINK_MAX_WARNINGS", "3"))
    anti_delete: bool = _env_bool("ANTI_DELETE", True)
    anti_view_once: bool = _env_bool("ANTI_VIEW_ONCE", True)
    anti_call: bool = _env_bool("ANTI_CALL", True)
    anti_bot: bool = _env_bool("ANTI_BOT", False)
    anti_spam: bool = _env_bool("ANTI_SPAM", True)
    anti_bad_word: bool = _env_bool("ANTI_BAD_WORD", False)
    bad_words: List[str] = field(
        default_factory=lambda: [w.lower() for w in _env_list("BAD_WORDS", "spamword1,spamword2")]
    )
    welcome_enabled: bool = _env_bool("WELCOME_ENABLED", True)
    goodbye_enabled: bool = _env_bool("GOODBYE_ENABLED", True)
    always_online: bool = _env_bool("ALWAYS_ONLINE", True)
    auto_typing: bool = _env_bool("AUTO_TYPING", False)
    auto_recording: bool = _env_bool("AUTO_RECORDING", False)
    auto_read_messages: bool = _env_bool("AUTO_READ_MESSAGES", False)


@dataclass
class BotSettings:
    bot_name: str = os.getenv("BOT_NAME", "JOEL XMD")
    repo_url: str = os.getenv("REPO_URL", "https://github.com/joeljamestech2/JOEL-MD")
    owner_name: str = os.getenv("OWNER_NAME", "Joel James")
    owner_number: str = os.getenv("OWNER_NUMBER", "255712345678").replace("+", "").strip()
    sudo_numbers: List[str] = field(
        default_factory=lambda: _env_list("SUDO_NUMBERS", "")
    )
    prefix: str = os.getenv("PREFIX", ".")
    mode: str = os.getenv("MODE", "public").lower()
    timezone: str = os.getenv("TIMEZONE", "Africa/Nairobi")
    footer_text: str = os.getenv("FOOTER_TEXT", "Powered by JOEL XMD Python Edition")
    sticker_pack: str = os.getenv("STICKER_PACK", "JOEL XMD")
    sticker_author: str = os.getenv("STICKER_AUTHOR", "joeljamestech2")
    pairing_method: str = os.getenv("PAIRING_METHOD", "pairing_code")
    pairing_phone: str = os.getenv("PAIRING_PHONE", "255712345678")
    session_path: Path = Path(os.getenv("SESSION_PATH", "data/session.sqlite3"))
    keep_alive: bool = _env_bool("KEEP_ALIVE", True)
    port: int = int(os.getenv("PORT", "8000"))
    enabled_plugins: List[str] = field(
        default_factory=lambda: _env_list("ENABLED_PLUGINS", "core,status,group,anti,media,downloader,search,fun,owner")
    )
    ai_api_base: str = os.getenv("AI_API_BASE", "https://api.openai.com/v1")
    ai_api_key: str = os.getenv("AI_API_KEY", "")
    ai_model: str = os.getenv("AI_MODEL", "gpt-4o-mini")
    auto_status: AutoStatusSettings = field(default_factory=AutoStatusSettings)
    anti: AntiSettings = field(default_factory=AntiSettings)

    def is_owner(self, sender_user: str) -> bool:
        cleaned = "".join(ch for ch in sender_user if ch.isdigit())
        return cleaned == self.owner_number or cleaned in self.sudo_numbers


settings = BotSettings()
