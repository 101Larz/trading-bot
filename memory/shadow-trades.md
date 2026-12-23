# Shadow Trades — Learning From Trades We Did NOT Take

Every candidate that was seriously considered but ended as NO_TRADE gets a row here. After 5 and 10 trading days the outcome is filled in, and a verdict is written. The goal is to learn whether our rules block winners (too strict) or correctly avoid losers (working as designed).

**Not an invitation to trade more.** A missed winner only matters if the same rule keeps missing winners. One miss is noise; a pattern is a signal.

## How a row is written (market-open Step 6)

Log a row for every symbol that reached the buy checklist or was a top-3 screener candidate and was NOT bought:

| Date | Symbol | Price at decision | Blocking rule(s) | Confidence | Thesis (one sentence) | +5d price | +5d % | +10d price | +10d % | Verdict |
|------|--------|-------------------|------------------|------------|-----------------------|-----------|-------|------------|--------|---------|

- **Blocking rule(s):** exact rule number from strategy.md Entry Criteria (e.g. "#3 momentum", "#8 sector concentration", "#7 MEDIUM confidence") or "macro filter" / "RSI" / "earnings window".
- **Price at decision:** the ask/last price at the time of the NO_TRADE decision.
- Leave +5d/+10d empty until reviewed.

## Verdicts (filled in by end-of-day Step 7c)

- **GOOD PASS** — would have lost ≥3% or stopped out. The rule protected us.
- **NEUTRAL** — moved less than ±3%. No information.
- **MISSED WIN** — would have gained ≥5%. Note which rule blocked it and whether the rule was right in principle.
- **LUCKY PASS** — rule blocked a trade that looked bad at the time but only got lucky; note if the reason for the pass was weak.

## Shadow Log

| Date | Symbol | Price at decision | Blocking rule(s) | Confidence | Thesis (one sentence) | +5d price | +5d % | +10d price | +10d % | Verdict |
|------|--------|-------------------|------------------|------------|-----------------------|-----------|-------|------------|--------|---------|
| 2026-12-23 | ARM | $184.03 (last trade, Alpaca IEX) | #1 trend (price below MA50 $191.62); R/R 1:1.6 fails 1:2 min; thin holiday tape | MEDIUM | "ARM nightly-screen rank-1 (Sharpe +0.784, momentum +29.6%) semis-thaw continuation — but live price now below MA50." | | | | | _pending_ |

## Rule Scorecard (updated by weekly review)

| Rule | Times it blocked a trade | Good passes | Missed wins | Verdict |
|------|--------------------------|-------------|-------------|---------|
