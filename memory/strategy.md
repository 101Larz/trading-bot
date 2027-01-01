# Core Trading Strategy

**READ THIS AT THE START OF EVERY SESSION.**

---

## Philosophy

This bot is a disciplined, trend-following momentum trader. We do not predict the future — we ride confirmed trends with strict risk controls. Capital preservation comes before profit generation.

---

## Dynamic Screening Universe (95 tickers — re-screened every pre-market session)

There is no fixed watchlist. Every pre-market session runs a live Markov + momentum + technical screen across 95 tickers and selects the top 3 candidates ranked by Sharpe. This ensures the bot always trades the best current opportunity rather than a stale list.

### Screening Universe

| Sector | Tickers |
|--------|---------|
| Technology | AAPL, MSFT, NVDA, GOOGL, AMZN, META, TSLA, AMD, INTC, CRM, ADBE, QCOM, TXN, NFLX, AVGO, ORCL, INTU, ACN, IBM, ADP |
| Semis / Storage | AMAT, LRCX, KLAC, MRVL, ARM, ASML, MU, WDC, SNDK, STX |
| Financials | JPM, V, MA, BAC, GS, MS, BLK, SCHW, SPGI, MCO, ICE, CME, AON, MMC, AIG, MET, PYPL, BRK-B |
| Healthcare | UNH, JNJ, ABBV, LLY, MRK, PFE, TMO, ABT, DHR, AMGN, ISRG, GILD, ELV, REGN, ZTS, SYK |
| Consumer | WMT, HD, PG, KO, PEP, COST, DIS, MCD, NKE, SBUX, MDLZ, PM |
| Energy | XOM, CVX |
| Industrials | HON, UPS, CAT, BA, RTX, GE, MMM |
| Materials / Utilities | LIN, NEE |
| ETFs / Broad Market | QQQ (Nasdaq 100), IWM (Russell 2000), EEM (MSCI Emerging Mkts), VGK (FTSE Europe), GLD (Gold), XLE (Energy sector), XLF (Financials sector), XLV (Healthcare sector) |

### Screen Criteria (all five must pass, applied in order)

| Gate | Phase | Threshold | What it tests |
|------|-------|-----------|---------------|
| Current regime | B — Markov Filter | = Bull | Confirms the stock is in an uptrend regime right now |
| Markov signal | B — Markov Filter | > 0 | P(Bull\|current) > P(Bear\|current) — forward-looking bias is positive |
| Stationary Bull% | B — Markov Filter | ≥ 40% | Long-run regime mix favours Bull (structural, not just recent) |
| Walk-forward Sharpe | B — Markov Filter | > 0.20 | The Markov signal generated real alpha over a 10-year backtest |
| 1-month return | C — Momentum Filter | > 0% | Current price > price 20 trading days ago — regime backed by real recent price action |

### Technical Entry Filter (Phase D — applied after Markov + momentum screen)

All candidates passing Phases B and C are then checked against:
- Price > MA20 **and** Price > MA50 (bullish alignment)
- RSI-14 between 35 and 70 at entry (Lars decided 2027-01-01; don't chase; RSI > 70 at entry = already extended)
- No earnings within the next 5 trading days

Note: the **exit** RSI threshold is 80 (higher than the entry cap of 70) — this gap lets winners run from RSI 70 up to 80 before the exit signal fires.

### Output: Top 3 by Sharpe

Candidates passing both screens are ranked by walk-forward Sharpe (descending). The top 3 are today's trade candidates. Step 6 of the pre-market routine performs deep research only on these three.

### Last Screen Results

The screener re-runs every session — check today's `memory/research/YYYY-MM-DD.md` for the current ranked candidates. The table below is a historical reference only.

| Date | Rank 1 | Rank 2 | Rank 3 | Notes |
|------|--------|--------|--------|-------|
| 2026-05-21 | MSFT (Sharpe ~0.69 proxy) | GOOGL | — | Pre-dynamic-screen era; inferred from session logs |
| 2026-05-26 | NVDA (RSI 62.5, Sharpe est.) | — | — | First session with NVDA post-earnings clear |

---

## Entry Criteria (all must be true)

1. **Trend confirmed**: Current price is above both the 20-day MA and 50-day MA (bullish alignment).
2. **Momentum not overextended**: RSI-14 is between 35 and 70 at entry. Avoid chasing overbought setups (RSI > 70).
3. **Momentum already visible**: Price must already be moving in the right direction — up at least 2% over the last 5 days. Do not enter a flat or stalling stock hoping it will move.
4. **News sentiment**: No significant negative catalysts in the last 48 hours (check via WebSearch + Alpaca news).
5. **Macro context**: S&P 500 (SPY) is not in a confirmed downtrend (SPY above its own 20-day MA).
6. **Risk budget available**: Position would not violate any rule in the Non-Negotiable Risk Rules table in CLAUDE.md.
7. **Confidence is HIGH**: MEDIUM confidence = NO_TRADE, no exceptions. If the thesis cannot be stated in one specific sentence, it is not HIGH confidence.
8. **No sector concentration**: Do not open a new position in a sector already represented by an open position (e.g. two semis at once). Correlated positions count as one risk.
9. **Stock price ≤ $500/share**: For stocks above $500/share, apply extra conservative sizing (max 2 shares) AND the early weakness stop is mandatory from day 1.
10. **Thesis is specific**: "AI exposure" or "defensive tech" are NOT valid theses. A valid thesis names the specific catalyst, timing, and why NOW is the right entry.

---

## Exit Criteria

| Trigger | Hold Required? | Action |
|---------|---------------|--------|
| Hard stop-loss: position down 5% from entry | No — exits immediately | CLOSE immediately, no exceptions |
| Early weakness stop: down 3% within first 3 days | No — exits immediately | CLOSE — trade is not working, no reason to wait for the full 5% |
| Resting hard stop: 5% below entry, GTC stop order at the broker (placed by `trade.py safe-buy` right after the fill) | No — Alpaca GTC order | Auto-closed by broker |
| RSI > 80 (overbought) | Yes — ≥3 days held | Consider full exit |
| Trend breakdown: price < MA20 AND MA20 < MA50 | Yes — ≥3 days held | Consider full exit |
| Profit target: position up 12% | Yes — ≥3 days held | Trim 50%; trail the rest |
| Macro reversal: SPY breaks below 50-day MA | No hold required | Reduce all positions to 50% immediately |
| Earnings in < 5 trading days | Yes — ≥3 days held | Exit entirely unless high-conviction thesis |

**Minimum hold period reduced to 3 days** (was 5). Signal-based exits are blocked for the first 3 days. Only hard stop (−5%) and early weakness stop (−3% within 3 days) can close before day 3.

### Why these changes (lessons from closed trades)
- The old 7% hard stop was too wide for volatile tech/semi stocks — most losses hit the full 7–8% before exiting
- Waiting 5 days before acting on weakness allowed losers to deepen; 3 days is enough to judge whether a trade is working
- The 15% trailing stop was never triggered (no position got anywhere close to +15%); 10% trailing is more realistic
- Early weakness rule (−3% in 3 days) is the most important addition — it cuts trades that go wrong immediately instead of holding through a full stop
- VGK was the only winner (+$22) vs avg loss of -$430 — risk/reward was 1:20, completely unsustainable. Wins must be allowed to run to at least 8% before trimming

### Risk/Reward Minimum (new — mandatory)

Every trade must have a planned risk/reward of at least **1:2** before entry:
- Calculate max loss: entry price × stop% × shares
- Calculate target gain: entry price × 10% × shares (minimum target; 10% target ÷ 5% stop = 1:2)
- If target gain < 2× max loss → NO_TRADE

This filters out setups where the potential win is too small relative to the risk taken.

### Lessons Protocol (mandatory after every closed trade)

After every closed trade, before the next session:
1. Open `memory/lessons.md`
2. Write a new lesson block at the top of the Lessons section
3. Identify which pattern from the Patroonanalyse table repeated
4. If a new pattern appears for the second time, add it to the table
5. Update `memory/performance.md` summary statistics

This is not optional. A session that closes a trade without writing a lesson has failed its process.

---

### Learning From Trades Not Taken (mandatory)

Every NO_TRADE candidate is logged in `memory/shadow-trades.md` and reviewed after 5 and 10 trading days (end-of-day Step 7c). The weekly review keeps a per-rule scorecard. A rule is only reviewed for loosening after ≥3 missed winners blocked by that same rule, and only the operator may change it. One missed winner is never a reason to bend a rule.

---

## Order Execution Rules

- **Always use limit orders.** Never place market orders.
- Buy limit: ask price + 0.25% (to ensure fill without overpaying).
- Sell limit: bid price − 0.25%.
- Time-in-force: `day` (cancel unfilled orders at close).
- Do not chase fills — if an order expires unfilled, reassess next session.

---

## Position Sizing Formula

```
Max shares = floor((portfolio_value × 0.08) / limit_price)
```

Never exceed this, even if confidence is HIGH.

---

## Research Sources (in priority order)

1. `python scripts/research.py snapshot` — Alpaca news + account state
2. `python scripts/market_data.py snapshot TICKER` — price bars, MAs, RSI
3. **WebSearch** for macro context and breaking news:
   - `"[TICKER] stock news today"`
   - `"S&P 500 market outlook this week"`
   - `"[TICKER] analyst upgrade downgrade"`

Do **not** use Perplexity. Use the built-in WebSearch tool.

---

## Research Log File Structure

Research sessions are stored as **one markdown file per trading day**:

```
memory/research/YYYY-MM-DD.md
```

- Each routine (pre-market, market-open, midday) **appends** a `## date — Routine` block to that day's file.
- Multiple routines on the same day write to the **same file** — no conflicts.
- Different calendar days never share a file — git merges are clean.
- The dashboard reads all `memory/research/*.md` files automatically.
- **Do not write to `memory/RESEARCH-LOG.md`** — that file is deprecated.

---

## Model in Use

- **Claude claude-opus-4-7** (`claude-opus-4-7`) for all trading decisions.
- Use extended thinking for ambiguous setups.
- The model ID for API calls is `claude-opus-4-7`.

---

## Paper Trading Phase

Stay in paper trading until:
- [ ] 30 trading days completed with journals for all
- [ ] Win rate ≥ 45% over at least 20 closed trades
- [ ] No daily loss limit breaches
- [ ] All risk rules validated in production simulation

Set `PAPER_MODE=false` and `APCA_BASE_URL=https://api.alpaca.markets` to go live.
