"""
Read-only MCP server for the Analyst agent (LangBot).

Exposes the trading bot's logs from GitHub (branch main) as four read-only tools.
It cannot trade, write, or touch Alpaca. It only needs a GitHub token with
READ-ONLY access (fine-grained, Contents: Read) to 101Larz/trading-bot.

Env vars:
  GITHUB_TOKEN   read-only fine-grained token (required)
  GITHUB_REPO    default 101Larz/trading-bot
  MCP_AUTH_TOKEN shared secret; clients must send "Authorization: Bearer <it>" (required)
  PORT           default 8000
"""
from __future__ import annotations

import base64
import json
import os
import re

import requests
from mcp.server.fastmcp import FastMCP

REPO = os.getenv("GITHUB_REPO", "101Larz/trading-bot")
API = f"https://api.github.com/repos/{REPO}"
MAX_CHARS = 12000  # keep answers small enough for the model

mcp = FastMCP("trading-bot-analyst", host="0.0.0.0", port=int(os.getenv("PORT", "8000")))

_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _headers() -> dict:
    token = os.getenv("GITHUB_TOKEN", "")
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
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
        text = text[:MAX_CHARS] + f"\n\n[cut off: file is {len(text)} chars; asked for the first {MAX_CHARS}]"
    return f"(source: {path})\n\n{text}"


def _list(folder: str) -> list[str]:
    data = _get(folder)
    if not isinstance(data, list):
        return []
    return sorted(i["name"] for i in data if i["type"] == "file" and i["name"].endswith(".md"))


def _check_date(d: str) -> str | None:
    return None if _DATE.match(d) else "Date must look like 2027-01-01."


@mcp.tool()
def get_status() -> str:
    """Latest run status of the trading bot (heartbeat.json): last routine, success/failure, equity, positions."""
    raw = _read("heartbeat.json")
    try:
        body = raw.split("\n\n", 1)[1]
        h = json.loads(body)
        keep = ["last_routine", "last_run_utc", "status", "status_reason", "alpaca_status",
                "portfolio_value_usd", "cash_usd", "open_positions_count", "open_positions", "merge_failed"]
        return "(source: heartbeat.json)\n" + json.dumps({k: h.get(k) for k in keep}, indent=2)[:MAX_CHARS]
    except Exception:
        return raw


@mcp.tool()
def get_research(date: str) -> str:
    """Research log of one trading day (all routines, decisions and reasons). date = YYYY-MM-DD."""
    err = _check_date(date)
    return err or _read(f"memory/research/{date}.md")


@mcp.tool()
def get_review(date: str) -> str:
    """The independent Reviewer's report for one day. date = YYYY-MM-DD."""
    err = _check_date(date)
    return err or _read(f"memory/reviews/{date}.md")


@mcp.tool()
def get_memory_file(name: str) -> str:
    """Read one bot memory file. name is one of: strategy, performance, lessons, shadow-trades, watchlist-notes."""
    allowed = {"strategy", "performance", "lessons", "shadow-trades", "watchlist-notes"}
    if name not in allowed:
        return f"Unknown file. Choose one of: {', '.join(sorted(allowed))}"
    return _read(f"memory/{name}.md")


@mcp.tool()
def list_days(kind: str = "research") -> str:
    """List available dates. kind = 'research' or 'reviews'."""
    folder = {"research": "memory/research", "reviews": "memory/reviews"}.get(kind)
    if not folder:
        return "kind must be 'research' or 'reviews'."
    names = _list(folder)
    return f"{len(names)} files in {folder}:\n" + "\n".join(n[:-3] for n in names[-40:])


def _app():
    """Streamable-HTTP app wrapped with a bearer-token check."""
    secret = os.getenv("MCP_AUTH_TOKEN", "")
    if not secret:
        raise SystemExit("MCP_AUTH_TOKEN is not set. Refusing to start an open server.")
    inner = mcp.streamable_http_app()

    async def app(scope, receive, send):
        if scope["type"] == "http":
            auth = dict(scope["headers"]).get(b"authorization", b"").decode()
            if auth != f"Bearer {secret}":
                await send({"type": "http.response.start", "status": 401, "headers": [(b"content-type", b"text/plain")]})
                await send({"type": "http.response.body", "body": b"unauthorized"})
                return
        await inner(scope, receive, send)

    return app


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(_app(), host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
