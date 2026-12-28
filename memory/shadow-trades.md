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
| 2026-12-23 | ARM | screener carry (no live quote read) | #1 trend (literal "Price > MA20 AND Price > MA50" fails — MA alignment "mixed"); R/R gate (1:1.6 < 1:2 min) | HIGH on screener Sharpe (+0.784), setup | Sole Phase-D survivor on nightly Markov+momentum+technical screen; semis sector thaw | | | | | |
| 2026-12-23 | AVGO | screener carry (no live quote read) | #2 momentum (RSI-14 = 71.6 > 70 entry cap) | — | Phase B+C pass as semi-with-AI exposure; fails entry overbought cap | | | | | |
| 2026-12-24 | TSLA | $411.15 (ask; bar $394.02) | Risk/Reward Min gate (1:1.60 < 1:2 min at 5% stop × 8% target) | HIGH on screener Sharpe (+0.654), Phase A–D clean | AI/autonomy momentum + FSD EU rollout + RSI 38 oversold bounce on bullish Markov Bull regime | | | | | |
| 2026-12-24 | GE | $374.81 (ask; bar $356.07) | Risk/Reward Min gate (1:1.60) + Entry criterion #4 (48h catalysts: GE9X engine redesign 12/21 + DZ Bank Sell 12/22 + further downgrade 12/23) | HIGH on screener Sharpe (+0.648), Phase A–D clean | Aerospace order flow (Korean Air $36B 12/19, Eva Airways $239M 12/23) + bullish MA alignment on Industrials sector thaw | | | | | |
| 2026-12-24 | TSLA | $395.47 (ask; bar $394.02) at 09:46 ET market-open | Market-open routine Step 4 #2 (RSI 38.34 < 40 floor). R/R gate now PASSES under updated strategy (5% stop × 10% target = 1:2.00) — blocker shifted vs pre-market. | HIGH on screener Sharpe (+0.654) | AI/autonomy momentum + FSD EU rollout; bullish MA alignment; +8.38% 5-day; earnings 21 TD out | | | | | |
| 2026-12-24 | GE | $358.54 (ask; bar $356.07) at 09:46 ET market-open | Market-open routine Step 4 #3 (48h negative catalysts persist: GE9X redesign 12/21 + DZ Bank Sell 12/22 + further downgrade 12/23). R/R gate now PASSES under updated strategy. | HIGH on screener Sharpe (+0.648) | Aerospace order flow (Korean Air $36B 12/19, Eva Airways $239M 12/23) + bullish MA alignment on Industrials | | | | | |
| 2026-12-28 | GOOGL | $292.91 (bar; ask $305.92 pre-market, spread wide) at 09:02 ET pre-market | Entry #1 strict bullish MA stack (MA20 $282.66 < MA50 $292.46 — no cross over weekend) + Rule #10 (no specific one-sentence catalyst) + Pattern #2/#5 historical caution (2026-06-10 lost −$330 on identical "generic AI/large-cap tech" MEDIUM-confidence setup) | below HIGH | Phase B+C+D literal pass with Sharpe +0.605, RSI 56.5, +7.3% 1M — but no specific Monday catalyst and MA20<MA50 structural gap unchanged vs 12/25 | | | | | |
| 2026-12-28 | GOOGL | $288.21 (ask; bar $292.91) at 09:46 ET market-open | Entry #1 strict bullish MA stack (MA20 $282.66 < MA50 $292.46 — no cross confirmed live); Rule #10 (no specific one-sentence catalyst); Pattern #2/#5 historical caution (2026-06-10 lost −$330 on identical "generic AI/large-cap tech" MEDIUM-confidence setup); live ask $288.21 BELOW bar $292.91 is additional confirmation the MA20>MA50 cross is not imminent | below HIGH | Phase D literal pass Sharpe +0.605, RSI 56.5, +7.3% 1M — but strict bullish MA stack unconfirmed, no fresh Monday catalyst, historical loss pattern binding | | | | | |

## Rule Scorecard (updated by weekly review)

Scorecard is cumulative over all shadow rows ever logged. "Verdict" is filled only when a rule has ≥3 reviewed rows (+5d / +10d filled).

| Rule | Times it blocked a trade | Good passes | Missed wins | Verdict |
|------|--------------------------|-------------|-------------|---------|
| R/R Minimum (1:2 at prior 8% target × 5% stop = 1:1.60 unreachable) | 3 (ARM 12/23, TSLA 12/24 pre, GE 12/24 pre) | 0 | 0 | **RESOLVED by rule change** (commit `4a21a84` on 12/24 moved target to 10% → 1:2.00; blocker shifted off R/R from market-open 12/24 onward). Cannot score missed wins/good passes until +5d review window (2026-12-30 / 2026-12-31) completes. |
| Entry #1 trend (literal MA20>MA50 bullish stack fails) | 1 (ARM 12/23) | 0 | 0 | Awaiting +5d review on 2026-12-30. |
| Entry #2 momentum / RSI entry cap (>70) | 1 (AVGO 12/23) | 0 | 0 | Awaiting +5d review on 2026-12-30. |
| Market-open Step 4 #2 — RSI floor (<40, routine-level stricter than strategy 35 floor) | 1 (TSLA 12/24 market-open) | 0 | 0 | Awaiting +5d review on 2026-12-31. |
| Entry #4 — 48h negative-catalyst window | 2 (GE 12/24 pre-market + 09:46 ET market-open on the same cluster) | 0 | 0 | Awaiting +5d review on 2026-12-31. |
| Entry #1 strict bullish MA stack (MA20<MA50) + Rule #10 specific thesis + Pattern #2/#5 historical | 2 (GOOGL 12/28 pre-market + 09:46 ET market-open — same blockers, live ask $288.21 below bar confirms cross not imminent) | 0 | 0 | Awaiting +5d review on 2027-01-05. |

### Weekly Review Answers — Week 11 (2026-12-21 → 2026-12-25)

1. **Rule that saved us the most this week?** None scored yet — no shadow row has reached its +5d review date. First reviews due 2026-12-30 (ARM/AVGO) and 2026-12-31 (TSLA/GE).
2. **Rule that cost us the most?** None scored yet (same reason).
3. **Rule at ≥3 MISSED WINs with consistent pattern?** No — zero MISSED WIN verdicts have been written yet. The R/R-minimum gate did hit 3 blocks this week, but those are not **missed wins**, they are **blocks pending outcome measurement**. No loosening proposal is warranted; the rule change on 12/24 already addressed the arithmetic (8% → 10% target brought R/R to exactly 1:2.00 so the gate is reachable). No lesson proposal written to `memory/lessons.md` under "Rule review proposals" this week.
4. **Avg loss of taken trades vs avg gain of skipped?** Taken: 12 losers × avg −$497.28 = −$5,967.32; 1 winner (+$22.42). Skipped (this week, awaiting outcome): N/A — verdicts not yet written. Cannot compare until +5d / +10d reviews populate.
