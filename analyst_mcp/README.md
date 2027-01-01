# Analyst MCP (read-only)

Small server that lets the Analyst agent in LangBot read the trading bot's logs from GitHub.
It can only READ: status, research logs, reviews, and a few memory files. It cannot trade.

Deploy as a separate Render "Web Service":
- Root directory: `analyst_mcp`
- Build command: `pip install -r requirements.txt`
- Start command: `python server.py`
- Environment variables (set in Render, never in chat or git):
  - `GITHUB_TOKEN`: fine-grained token, repo 101Larz/trading-bot, permission Contents = Read-only
  - `MCP_AUTH_TOKEN`: a long random string you make up; LangBot sends it as `Authorization: Bearer <it>`
- MCP URL for LangBot: `https://<your-service>.onrender.com/mcp`
