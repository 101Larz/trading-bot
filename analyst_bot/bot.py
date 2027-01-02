"""Slack front-end for the Analyst. Socket Mode: no public URL needed. Read-only."""
from __future__ import annotations

import logging
import os
import re
import time
from collections import deque

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

import agent

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("analist")

ALLOWED = {u.strip() for u in os.getenv("ALLOWED_USER_IDS", "").split(",") if u.strip()}
MAX_PER_HOUR = int(os.getenv("MAX_QUESTIONS_PER_HOUR", "30"))
_asked: deque[float] = deque()


def _allowed(user: str) -> bool:
    return (not ALLOWED) or user in ALLOWED


def _rate_ok() -> bool:
    now = time.time()
    while _asked and now - _asked[0] > 3600:
        _asked.popleft()
    if len(_asked) >= MAX_PER_HOUR:
        return False
    _asked.append(now)
    return True


def to_slack(text: str) -> str:
    """Claude writes Markdown (**bold**); Slack wants *bold*. Headings become bold lines."""
    text = re.sub(r"^#{1,6}\s*(.+)$", r"*\1*", text, flags=re.M)
    return re.sub(r"\*\*(.+?)\*\*", r"*\1*", text)


def handle_question(text: str, user: str, role: str | None = None) -> str:
    if not _allowed(user):
        return "Sorry, ik praat alleen met Lars."
    question = re.sub(r"<@[A-Z0-9]+>", "", text).strip()
    if not question:
        return "Stel me een vraag over de trading bot, bijvoorbeeld: hoe ging het gisteren?"
    if not _rate_ok():
        return "Ik heb dit uur al veel vragen gehad. Probeer het over een poosje opnieuw."
    try:
        return to_slack(agent.answer(question, role=role))
    except Exception:
        log.exception("answer failed")
        return "Er ging iets mis bij het beantwoorden. Probeer het straks nog eens."


def build_app(token: str | None = None, role: str | None = None) -> App:
    app = App(token=token or os.environ["SLACK_BOT_TOKEN"])

    @app.event("app_mention")
    def on_mention(event, say):
        if event.get("bot_id"):
            return
        say(text=handle_question(event.get("text", ""), event.get("user", ""), role), thread_ts=event.get("thread_ts") or event["ts"])

    @app.event("message")
    def on_message(event, say):
        # Direct messages only; channel chatter is ignored (channels need an @mention).
        if event.get("bot_id") or event.get("subtype") or event.get("channel_type") != "im":
            return
        say(text=handle_question(event.get("text", ""), event.get("user", ""), role))

    return app


def main() -> None:
    if not ALLOWED:
        log.warning("ALLOWED_USER_IDS is not set: anyone in the workspace can ask questions.")
    handlers = [SocketModeHandler(build_app(role=agent.ROLE), os.environ["SLACK_APP_TOKEN"])]
    # Optional extra bots in the same service, each with its own Slack app and tokens.
    for prefix, role in (("RISK", "risicomanager"), ("TRADER", "trader")):
        bot_t, app_t = os.getenv(f"{prefix}_SLACK_BOT_TOKEN"), os.getenv(f"{prefix}_SLACK_APP_TOKEN")
        if bot_t and app_t:
            handlers.append(SocketModeHandler(build_app(bot_t, role), app_t))
            log.info("%s enabled in this service.", role.capitalize())
    for h in handlers[:-1]:
        h.connect()
    handlers[-1].start()  # blocks


if __name__ == "__main__":
    main()
