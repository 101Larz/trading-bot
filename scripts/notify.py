"""
Notification dispatcher: email (SendGrid), Slack webhook, Discord webhook.
All channels are optional — missing env vars simply skip that channel.
"""

import os
import sys
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

SENDGRID_KEY = os.getenv("SENDGRID_API_KEY", "")
FROM_EMAIL = os.getenv("NOTIFY_FROM_EMAIL", "")
TO_EMAIL = os.getenv("NOTIFY_TO_EMAIL", "")
SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK_URL", "")
DISCORD_WEBHOOK = os.getenv("DISCORD_WEBHOOK_URL", "")

# Every dispatch is appended here so the reviewer can check what was actually sent.
LOG_PATH = Path(__file__).parent.parent / "memory" / "notifications.jsonl"


def _log(kind: str, subject: str, body: str, results: dict) -> None:
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        entry = {
            "ts_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "kind": kind,
            "subject": subject,
            "body": body[:1000],
            "slack_configured": bool(SLACK_WEBHOOK),
            "results": results,
        }
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except Exception as e:  # logging must never break a routine
        print(f"[notify] Could not write notification log: {e}")


def send_email(subject: str, body: str) -> bool:
    if not SENDGRID_KEY or not FROM_EMAIL or not TO_EMAIL:
        print("[notify] SendGrid not configured — skipping email.")
        return False

    payload = {
        "personalizations": [{"to": [{"email": TO_EMAIL}]}],
        "from": {"email": FROM_EMAIL},
        "subject": subject,
        "content": [{"type": "text/plain", "value": body}],
    }
    r = requests.post(
        "https://api.sendgrid.com/v3/mail/send",
        headers={"Authorization": f"Bearer {SENDGRID_KEY}", "Content-Type": "application/json"},
        json=payload,
        timeout=15,
    )
    if r.status_code in (200, 202):
        print(f"[notify] Email sent to {TO_EMAIL}")
        return True
    print(f"[notify] Email failed: HTTP {r.status_code} — {r.text[:200]}")
    return False


def send_slack(message: str) -> bool:
    if not SLACK_WEBHOOK:
        return False
    r = requests.post(SLACK_WEBHOOK, json={"text": message}, timeout=10)
    if r.status_code == 200:
        print("[notify] Slack message sent.")
        return True
    print(f"[notify] Slack failed: HTTP {r.status_code}")
    return False


def send_discord(message: str) -> bool:
    if not DISCORD_WEBHOOK:
        return False
    r = requests.post(DISCORD_WEBHOOK, json={"content": message[:2000]}, timeout=10)
    if r.status_code in (200, 204):
        print("[notify] Discord message sent.")
        return True
    print(f"[notify] Discord failed: HTTP {r.status_code}")
    return False


def send_all(subject: str, body: str, kind: str = "info"):
    """Send to all configured channels and log what happened."""
    slack_limit = 2500 if kind == "research" else 500
    results = {
        "email": send_email(subject, body),
        "slack": send_slack(f"*{subject}*\n{body[:slack_limit]}"),
        "discord": send_discord(f"**{subject}**\n{body[:1800]}"),
    }
    _log(kind, subject, body, results)


def send_daily_digest(journal_date: str | None = None):
    """Send today's journal (or, if missing, today's research log) to all channels."""
    date = journal_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    root = Path(__file__).parent.parent
    journal_path = root / "journal" / f"{date}.md"
    research_path = root / "memory" / "research" / f"{date}.md"

    if journal_path.exists():
        send_all(f"Trading Agent Daily Digest — {date}", journal_path.read_text(encoding="utf-8"))
    elif research_path.exists():
        send_all(
            f"Trading Agent Daily Digest — {date} (no journal, research log instead)",
            research_path.read_text(encoding="utf-8"),
        )
    else:
        send_failure(f"Daily digest {date}: neither journal/{date}.md nor memory/research/{date}.md exists.")


def send_trade_alert(symbol: str, side: str, qty: float, price: float, reasoning: str):
    msg = (
        f"TRADE EXECUTED: {side.upper()} {qty} {symbol} @ ${price:.2f}\n"
        f"Reasoning: {reasoning}"
    )
    send_all(f"Trade Alert — {symbol}", msg, kind="trade")


def send_risk_alert(message: str):
    send_all("RISK ALERT — Trading Bot", message, kind="risk")


def send_failure(message: str):
    """A routine or step was blocked/failed. Send EVERY time, never suppress repeats."""
    send_all("BOT PROBLEM — Trading Bot", message, kind="failure")


REPO_URL = "https://github.com/101Larz/trading-bot/blob/main/"


def send_research(routine: str, summary: str, repo_path: str = ""):
    """Short research summary (5-8 lines) plus a link to the full write-up on GitHub."""
    body = summary.strip()[:1800]
    if repo_path:
        body += f"\n<{REPO_URL}{repo_path.lstrip('/')}|Volledig verslag op GitHub>"
    send_all(f"Research — {routine}", body, kind="research")


def send_summary(message: str):
    """One line per routine run so you can see that it ran."""
    send_all("Run summary", message, kind="summary")


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "digest"

    if action == "digest":
        send_daily_digest()
    elif action == "test":
        send_all("Test Notification", "This is a test from the trading bot notify.py script.", kind="test")
    elif action == "risk":
        send_risk_alert(sys.argv[2] if len(sys.argv) > 2 else "Test risk alert")
    elif action == "trade":
        send_all("Trade Alert", sys.argv[2] if len(sys.argv) > 2 else "Test trade alert", kind="trade")
    elif action == "fail":
        send_failure(sys.argv[2] if len(sys.argv) > 2 else "Test failure alert")
    elif action == "research":
        send_research(
            sys.argv[2] if len(sys.argv) > 2 else "Research",
            sys.argv[3] if len(sys.argv) > 3 else "Test research summary",
            sys.argv[4] if len(sys.argv) > 4 else "",
        )
    elif action == "summary":
        send_summary(sys.argv[2] if len(sys.argv) > 2 else "Test summary")
    else:
        print("Usage: python notify.py [digest|test|risk 'msg'|trade 'msg'|fail 'msg'|summary 'msg'|research 'routine' 'summary' 'repo/path.md']")
