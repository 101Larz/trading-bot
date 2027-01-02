"""Claude + the read-only tools. answer(question) -> text. Cannot trade or write anything."""
from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path

import reader
import risk_calc

ROLE = os.getenv("ROLE", "analist")

MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")
MAX_ROUNDS = 6
MAX_TOKENS = 900

TOOLS = [
    {"name": "get_status", "description": "Latest run status of the trading bot (heartbeat): last routine, success/failure, equity, positions.",
     "input_schema": {"type": "object", "properties": {}}},
    {"name": "get_research", "description": "Research log of one trading day (routines, decisions, reasons). date = YYYY-MM-DD.",
     "input_schema": {"type": "object", "properties": {"date": {"type": "string"}, "offset": {"type": "integer"}}, "required": ["date"]}},
    {"name": "get_review", "description": "The independent Reviewer's report for one day. date = YYYY-MM-DD.",
     "input_schema": {"type": "object", "properties": {"date": {"type": "string"}, "offset": {"type": "integer"}}, "required": ["date"]}},
    {"name": "get_memory_file", "description": "One bot memory file: strategy, performance, lessons, shadow-trades or watchlist-notes. Long files come in parts of 12000 characters; the newest entries are at the top. Use offset to read the next part.",
     "input_schema": {"type": "object", "properties": {"name": {"type": "string"}, "offset": {"type": "integer"}}, "required": ["name"]}},
    {"name": "check_trade", "description": "Risk check of a proposed BUY against the fixed limits, using the latest portfolio state. Returns exact numbers and per-rule pass/fail.",
     "input_schema": {"type": "object", "properties": {"symbol": {"type": "string"}, "shares": {"type": "number"}, "price": {"type": "number"}}, "required": ["symbol", "shares", "price"]}},
    {"name": "order_ticket", "description": "Build a PROPOSED buy order (limit ask+0.25%, 5% stop, target, risk) for a symbol, share count and the current ask. Proposal only, nothing is placed.",
     "input_schema": {"type": "object", "properties": {"symbol": {"type": "string"}, "shares": {"type": "number"}, "ask": {"type": "number"}}, "required": ["symbol", "shares", "ask"]}},
    {"name": "list_days", "description": "List available dates. kind = 'research' or 'reviews'.",
     "input_schema": {"type": "object", "properties": {"kind": {"type": "string"}}}},
]

_DISPATCH = {
    "get_status": lambda a: reader.get_status(),
    "get_research": lambda a: reader.get_research(str(a.get("date", "")), int(a.get("offset", 0) or 0)),
    "get_review": lambda a: reader.get_review(str(a.get("date", "")), int(a.get("offset", 0) or 0)),
    "get_memory_file": lambda a: reader.get_memory_file(str(a.get("name", "")), int(a.get("offset", 0) or 0)),
    "check_trade": lambda a: risk_calc.check_trade(str(a.get("symbol", "")), float(a.get("shares", 0)), float(a.get("price", 0))),
    "order_ticket": lambda a: risk_calc.order_ticket(str(a.get("symbol", "")), float(a.get("shares", 0)), float(a.get("ask", 0))),
    "list_days": lambda a: reader.list_days(str(a.get("kind", "research"))),
}


def _tools(role: str | None = None) -> list:
    # The analyst has no rule calculator; the risk manager has it.
    r = role or ROLE
    extra = {"risicomanager": {"check_trade"}, "trader": {"order_ticket", "check_trade"}}.get(r, set())
    return [t for t in TOOLS if t["name"] in extra or t["name"] not in {"check_trade", "order_ticket"}]


def _system(role: str | None = None) -> str:
    name = {"risicomanager": "instructions_risicomanager.md", "trader": "instructions_trader.md"}.get(role or ROLE, "instructions.md")
    text = (Path(__file__).parent / name).read_text(encoding="utf-8")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return text + f"\n\nVandaag is {today} (UTC)."


def _run_tool(name: str, args: dict, role: str | None = None) -> str:
    fn = _DISPATCH.get(name)
    if not fn or name not in {t["name"] for t in _tools(role)}:
        return f"Unknown tool {name}."
    try:
        return fn(args or {})
    except Exception as exc:  # network / GitHub errors must not crash the bot
        return f"Tool error: {type(exc).__name__}: {exc}"


def answer(question: str, client=None, role: str | None = None) -> str:
    if client is None:
        import anthropic
        client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    messages = [{"role": "user", "content": question[:2000]}]
    for _ in range(MAX_ROUNDS):
        resp = client.messages.create(model=MODEL, max_tokens=MAX_TOKENS, system=_system(role), tools=_tools(role), messages=messages)
        if resp.stop_reason != "tool_use":
            return "".join(b.text for b in resp.content if b.type == "text").strip() or "(geen antwoord)"
        messages.append({"role": "assistant", "content": resp.content})
        results = [
            {"type": "tool_result", "tool_use_id": b.id, "content": _run_tool(b.name, b.input, role)}
            for b in resp.content if b.type == "tool_use"
        ]
        messages.append({"role": "user", "content": results})
    return "Ik kwam er niet uit binnen het aantal stappen dat ik mag zetten. Stel de vraag wat kleiner."
