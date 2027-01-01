"""Read-only access to the trading bot's logs on GitHub (branch main). No write calls exist here."""
from __future__ import annotations

import base64
import json
import os
import re

import requests

REPO = os.getenv("GITHUB_REPO", "101Larz/trading-bot")
API = f"https://api.github.com/repos/{REPO}"
MAX_CHARS = 12000
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MEMORY_FILES = {"strategy", "performance", "lessons", "shadow-trades", "watchlist-notes"}


def _headers() -> dict:
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.getenv("GITHUB_TOKEN", "")
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def _get(path: str):
    r = requests.get(f"{API}/contents/{path}", headers=_headers(), params={"ref": "main"}, timeout=15)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    return r.json()


def _read(path: str) -> str:
    data = _get(path)
    if data is None:
        return f"Not found on main: {path}"
    if isinstance(data, list):
        return "That path is a folder, not a file."
    text = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS] + f"\n\n[cut off after {MAX_CHARS} characters]"
    return f"(source: {path})\n\n{text}"


def get_status() -> str:
    raw = _read("heartbeat.json")
    try:
        h = json.loads(raw.split("\n\n", 1)[1])
        keep = ["last_routine", "last_run_utc", "status", "status_reason", "alpaca_status",
                "portfolio_value_usd", "cash_usd", "open_positions_count", "open_positions", "merge_failed"]
        return "(source: heartbeat.json)\n" + json.dumps({k: h.get(k) for k in keep}, indent=2)[:MAX_CHARS]
    except Exception:
        return raw


def get_research(date: str) -> str:
    return "Date must look like 2027-01-01." if not _DATE.match(date) else _read(f"memory/research/{date}.md")


def get_review(date: str) -> str:
    return "Date must look like 2027-01-01." if not _DATE.match(date) else _read(f"memory/reviews/{date}.md")


def get_memory_file(name: str) -> str:
    if name not in MEMORY_FILES:
        return f"Unknown file. Choose one of: {', '.join(sorted(MEMORY_FILES))}"
    return _read(f"memory/{name}.md")


def list_days(kind: str = "research") -> str:
    folder = {"research": "memory/research", "reviews": "memory/reviews"}.get(kind)
    if not folder:
        return "kind must be 'research' or 'reviews'."
    data = _get(folder)
    names = sorted(i["name"][:-3] for i in data if isinstance(data, list) and i["name"].endswith(".md")) if isinstance(data, list) else []
    return f"{len(names)} files in {folder}:\n" + "\n".join(names[-40:])
