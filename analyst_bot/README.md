# Analyst bot (Slack, read-only)

Answers Lars's questions in Slack about the trading bot, using Claude and the bot's logs on GitHub.
It can only READ (status, research logs, reviews, a few memory files). It cannot trade or write.

Railway service (worker, no public URL needed):
- Root directory: `analyst_bot`
- Start command: `python bot.py`   (build: `pip install -r requirements.txt`)
- Variables (set in Railway only, never in git or chat):
  - `SLACK_BOT_TOKEN`     xoxb-...
  - `SLACK_APP_TOKEN`     xapp-...  (Socket Mode)
  - `ANTHROPIC_API_KEY`   Claude key (set a monthly limit in the Console)
  - `GITHUB_TOKEN`        fine-grained, Contents: Read-only, repo 101Larz/trading-bot
  - `ALLOWED_USER_IDS`    your Slack member ID (recommended; others are refused)
  - optional: `ANTHROPIC_MODEL` (default claude-sonnet-5-5), `MAX_QUESTIONS_PER_HOUR` (default 30)

Slack app needs: Socket Mode on; bot scopes app_mentions:read, chat:write, channels:history, im:history, im:write;
events app_mention + message.im; App Home > Messages Tab enabled.

## Second role: Risicomanager
Same code, second Railway service with `ROLE=risicomanager` (default `analist`).
It answers in the role of risk manager and gets one extra tool, `check_trade` (pure arithmetic against the fixed limits,
using the latest `heartbeat.json`). It advises only; it cannot place or change orders.
Needs its own Slack app (same scopes/events as the Analist) and its own `SLACK_BOT_TOKEN` / `SLACK_APP_TOKEN`;
the other variables (`ANTHROPIC_API_KEY`, `GITHUB_TOKEN`, `ALLOWED_USER_IDS`) are the same as for the Analist.

### Both bots in one Railway service (no extra cost for a second service)
Leave `ROLE` unset (Analist) and add `RISK_SLACK_BOT_TOKEN` + `RISK_SLACK_APP_TOKEN` (the Risicomanager Slack app's tokens).
The service then runs both bots. The other variables are shared.

### Third role: Trader (proposals only)
Own Slack app; variables `TRADER_SLACK_BOT_TOKEN` + `TRADER_SLACK_APP_TOKEN` in the same Railway service.
Tool `order_ticket` builds a PROPOSED order (limit ask+0.25%, 5% stop, target, risk checks). It places nothing:
the service has no Alpaca keys and no write access. Order placement stays with the scheduled routines (`scripts/trade.py safe-buy`).
