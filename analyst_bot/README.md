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
