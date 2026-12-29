# Lessons Learned

Agent appends new lessons here after significant trades or market events. Read before every session.

---

## Format

Each lesson follows this template:

```
### YYYY-MM-DD — [SYMBOL]: [één zin wat er gebeurde]
**What happened:** Entry [datum], exit [datum], [shares] shares, entry $[prijs], exit $[prijs], P&L [bedrag], hold [dagen] dagen.
**What went wrong / right:** [Concrete root cause — niet generiek]
**Rule change or reminder:** [Één specifieke actie of regel die dit voorkomt]
```

---

## Lessons

### 2026-12-29 — Nightly Screener (session_01WQwb7QKwP98XrHcH8XA2Mh, fired 00:05 UTC / 01:05 CET). Not a lesson about a closed trade; a process note at a decision-informing universe shift. The nightly Markov+momentum+technical screen produced **3 Phase-D survivors for Tuesday 2026-12-29 pre-market: STX (Rank 1, Sharpe +1.554, RSI 66.94, +19.2% 1M, $566.77), AMD (Rank 2, Sharpe +1.319, RSI 61.24, +14.0% 1M, $507.39), ARM (Rank 3, Sharpe +0.609, RSI 68.90, +9.1% 1M, $158.45)**. Alpaca `/v2/account` 200 OK at 00:06 UTC; equity $94,038.59, cash $89,368.60 (95.03%), 1 position (GE 13 @ $360.40 UPL −$15.21), 1 open order (GE 15% trailing-stop GTC). **Material universe shift vs 2026-12-28 run:** GE (Rank 1 yesterday) → **regime Sideways** today (Markov signal +0.207 but Phase B regime gate FAILED); GOOGL (Rank 2 yesterday) → **regime Bear** today (signal 0.000). GE's regime flip is a Markov re-score, not a strategy.md exit trigger — the open 13-share GE position still passes bullish MA stack (bar $340.14 vs MA20 $340.47 / MA50 $325.65 — bar 0.1% below MA20 on one print, requires MA20<MA50 crossover for a strategy exit), RSI 62.65, hard stop $342.38 and trailing stop $306.578 unviolated. **The three new survivors share a single dominant risk overlay:** all three are semiconductor-complex (STX storage, AMD CPU/GPU, ARM IP) and all three are directly impacted by the **Export Controls Modernization Act of 2026** passed US House 12/22 (unanimous), with fresh 12/28 price-decline headlines on AMD (fiscal.ai 12:31 UTC) and ARM (fiscal.ai 19:02 UTC). STX's most recent negative is the 12/03 Goldman downgrade Buy→Neutral, offset by Morgan Stanley's 11/30 high-conviction add — STX is the cleanest of the three on the 48h-catalyst gate, which will matter for pre-market Step 6 Entry #4. **Pattern-history flags for pre-market:** STX historically lost −$922.72 on 2026-10-02 (Patterns #1 Te laat gestopt + #2 MEDIUM confidence + #4 Hoge stuksprijs); current $566.77 > $500/share cap so strategy.md Rule #9 forces max 2 shares OR mandatory day-1 early weakness stop. AMD historically lost −$520.44 on 2026-07-16 (generic "semi recovery" thesis, Patterns #1/#2/#4); one prior loss, 5+ months stale, 20-TD cooldown rule does NOT trigger on one loss; $507.39 > $500/share cap also hits Rule #9. ARM has no prior Larz trade history; BofA PT cut $230→$175 on 12/14 adds to the negative stack. **Sector-concentration gate (Entry #8) is binding:** tomorrow's pre-market can select AT MOST ONE of the three; opening two semis at once lost $1,349 the same day on NVDA+MU 2026-09-14 and must not be repeated. GE is Industrials — no overlap with semis sector — so the single new-entry slot remains available in principle, subject to Entry criteria. **Pre-market Step 6 inputs ranked by near-term Entry #4 clean-ness:** (1) STX cleanest on 48h-catalyst but Morgan-Stanley-high-conviction-buy + >$500 cap = HIGH confidence is defensible IF a specific one-sentence catalyst clears Rule #10 (not a generic "storage/AI" repeat of the 2026-10-02 setup); (2) AMD actively failing Entry #4 on 12/28 export-controls news (<24h fresh), needs dust to settle; (3) ARM failing Entry #4 on same 12/28 news AND stacked PT cut. Likely pre-market outcome: NO_TRADE on AMD and ARM pending Entry #4 roll-off; STX requires a specific one-sentence thesis and ≥$500 sizing discipline to clear all 10 Entry criteria + Rules #8/#9/#10. **Shadow rows:** none added today — per protocol screener is a scanner, shadow rows are market-open Step 6's job when a top-3 candidate is actually evaluated for entry against the full Entry criteria. **MMC data-source outage persists** (10th consecutive session); still single-ticker, still not operationally blocking but on the watch list. Next routine: Pre-Market Research Tuesday 2026-12-29 09:00 ET.

### 2026-12-28 — End-of-Day (session_01WQwb7TNpLoHinrickhraAJ, fired 21:15 UTC / 16:15 ET). Not a lesson about a closed trade; zero-trade note (per Step 7b) and Day-1 hold reflection on the sole open position. Alpaca `/v2/account` 200 OK end-of-day; equity $94,038.59 vs opening $94,053.80 → **Day P&L −$15.21 / −0.016%**, realized $0.00, unrealized −$15.21 (GE only). Daily loss limit −$2,821.59 **NOT breached** (buffer $2,806.38). GE 13 shares @ $360.40 avg held cleanly on Day 1: current $359.23, UPL −$15.21 / −0.325%, position 4.97% of equity, RSI 60.73 unchanged, MA20 $338.71 > MA50 $324.71 bullish stack intact, hard stop $342.38 (buffer 4.69%), early-weakness stop $349.59 (buffer 2.68%), broker 15% trailing GTC walked HWM $360.26 → **$360.68** (+$0.42) and stop $306.22 → **$306.578** across the full trading day — functioning exactly as designed. No stops threatened at any intraday read (market-open 14:46, midday 17:34, EOD 21:15). No positions closed today; no new trades at midday or EOD; the one open order at close is the GE trailing stop (no `day` TIF orders to cancel — nothing was auto-cancelled by Alpaca at 16:00 ET because none was open). GOOGL carried NO_TRADE from pre-market through close unchanged (strict bullish MA stack never reconfirmed — MA20 $282.66 < MA50 $292.46 at bar; live ask $288.21 at 09:46 ET was **below** MA50; same three blockers held all day). SPY macro **improved** across the session: live ask $735.52 at market-open (below MA50 $736.45) → $737.23 at midday (above MA50) → bar $740.23 at EOD read; Entry criterion #5 passes with wide buffer at close. No fresh GE catalyst since the 12/21–12/23 cluster now >4 TDs stale; WebSearch for 12/28 close coverage returned nothing same-day (expected at 21:15 UTC). Shadow reviews: none due at EOD today (first +5d review window is 2026-12-31 EOD for ARM/AVGO/TSLA/GE). Zero lessons on a closed trade because zero trades closed; **the one process observation worth banking**: the 12-TD zero-trade streak ending on an entry whose Day-1 behaviour is a −$15 drift with the broker trail walking up in the right direction is the shape we want — if the next 2 TDs stay inside the manual stop bands and the thesis stays uncompromised, the 3-TD minimum hold completes cleanly and the 15% broker trail takes over as the operative risk control. **MMC data-source outage persists (9th consecutive session now)**; still single-ticker, not operationally blocking but worth tracking for a second ticker failing the same way. Next routine: Pre-Market Research Tuesday 2026-12-29 09:00 ET.

### 2026-12-28 — Market-Open (session_01WQwb7SvMsT8pH4uzty5SQu, fired 14:45 UTC / 09:45 ET). Not a lesson about a closed trade; a process note — the first entry in 12 trading weeks. Alpaca `/v2/account` 200 OK at 14:46 UTC: pre-trade equity $94,053.80 / 100% cash / 0 positions / 0 orders — unchanged bar-for-bar vs pre-market (14:02 UTC). Live quotes at 14:46 UTC confirmed pre-market prep **bar-for-bar on GE**: ask $360.76, bid $360.07 (+0.18% vs pre-market bar $360.12, well inside the ±1% execution gate), RSI 60.73 unchanged, MA20 $338.71 > MA50 $324.71 bullish stack intact, Alpaca news clean 12/26–12/28 and WebSearch returned no fresh 12/28 negative headline. **GOOGL diverged slightly WORSE live**: ask $288.21 now **below** MA50 $292.46 (pre-market bar $292.91 was marginally above MA50; live ask is below), confirming the strict bullish MA stack is not just unconfirmed but moving away from the cross. All 5 routine Step 4 checklist items PASS for GE (price > MA20 > MA50, RSI 60.73 ∈ [40,65], no 48h negative catalyst, SPY $735.58 > MA20 $720.70, risk rules fit at 5% sizing). **GE BUY executed at 09:47 ET: 13 shares @ $360.40 avg fill, buy order a2784fd4-24b5-407d-a661-db80641f48b3, trailing stop d4c50a02-d4be-4ad4-9402-b0646ce13136 (15% GTC, stop $306.22, HWM $360.26).** Position size chose **5.00% (routine Step 4 formula `floor(equity×0.05/ask)`)** rather than pre-market's planned 8%/20 shares — the routine's explicit text was followed step-by-step per the task directive, and conservative sizing on the first entry out of a 12-week dry spell is defensible on its own merits; R/R still 1:2.00 at the 5% stop × 10% target config. **Two script/strategy divergences noted, non-blocking**: (a) `trade.py safe-buy` places a market order, not the limit order strategy.md specifies — the script is the production execution path, accepted as-is; (b) the trailing stop is 15% (script default), not 10% (strategy.md) — the manual hard stop at $342.38 and early-weakness stop at $349.59 remain the operative risk controls, checked at midday and EOD. Post-trade: equity $94,053.15, cash $89,368.60, UPL −$0.65 on GE, position 4.98% of equity. **GOOGL NO_TRADE**: shadow row logged at live ask $288.21 (cross NOT imminent — ask moved **below** MA50 vs pre-market). Zero other Entry criteria failures cost us anything today — the 12-TD zero-trade streak ends on the earliest clean setup. **New lesson for the next GE-like candidate**: when routine and strategy disagree on sizing (5% vs 8%), the routine wins by the task directive; the margin is gained back on the next identical setup only if we show discipline on this one — which means managing GE through the full 3-TD minimum hold and letting the 15% broker trail do the work alongside the manual 5% hard stop watch. MMC data-source outage persists (eighth consecutive session now); still single-ticker, not operationally blocking.

### 2026-12-28 — Pre-market routine (session_01WQwb7QM4MCm7C3PnkAdFVn, fired 14:02 UTC / 09:02 ET). Not a lesson about a closed trade; a process note at the first post-weekend decision point. Alpaca `/v2/account` 200 OK: equity $94,053.80 / 100% cash / 0 positions / 0 orders — unchanged bar-for-bar vs nightly-screener (00:06 UTC) and weekly-review (12/25 22:10 UTC). Reconciliation trivial (nothing open, three outage stop-outs already reconciled 12/23 midday). Live snapshots on the two nightly-screener Phase-D survivors confirmed heartbeat prep **bar-for-bar**: GE $360.12 bar / RSI 60.73 / MA20 $338.71 > MA50 $324.71 (clean bullish stack) / +13.6% 1M; GOOGL $292.91 bar / RSI 56.5 / MA20 $282.66 < MA50 $292.46 (MA20 remains **below** MA50 — the cross required by 12/25 heartbeat preconditions has NOT happened over the weekend, as expected since markets were fully closed). **GE verdict: LIKELY BUY at market-open.** All Entry criteria pass under strategy.md: #1 bullish MA stack TRUE, #2 RSI 60.73 in 35-70 range, #3 momentum +13.6% 1M (far above +2%/5D minimum), #4 48h negative-catalyst cluster from 12/21-12/23 now >96h stale and no fresh 12/26-12/27 weekend headline (WebSearch + `research.py news GE` both clean after 12/23), #5 SPY above MA20 and MA50, #6 20 shares × $361.02 = $7,220.40 (7.68% < 8% cap), #7 HIGH confidence, #8 no sector concentration (0 positions), #9 $361.02 < $500/share cap, #10 specific thesis stated as one sentence (Korean Air $36B 12/19 + Eva Airways $239M 12/23 feeding engine-services backlog, 17 TDs to earnings, invalidation = break below MA20 or fresh engine-program negative). R/R 1:2.00 at $361.02 limit / $342.97 stop / $397.12 target. Market-open 09:45 ET owns execution — a +4.5% gap above $376.47 or a fresh negative weekend-breaking headline between 09:30-09:45 ET converts GE back to NO_TRADE. **GOOGL verdict: NO_TRADE.** Blocking rules: Entry #1 strict bullish MA stack NOT met (MA20 $282.66 < MA50 $292.46, gap $9.80 roughly unchanged vs 12/25), Rule #10 (no fresh specific one-sentence catalyst, just reiterated analyst PT raises), Pattern #2/#5 historical caution (2026-06-10 lost -$330 on identical "generic AI/large-cap tech" setup) — three independent blockers, any one is sufficient to pass. Shadow row written to `memory/shadow-trades.md` with price-at-decision $292.91 (bar) and the three blocking rules. First time in 12 TDs the pre-market screener has produced a candidate clearing all Entry criteria — the 12-week zero-trade streak ends today if market-open executes GE cleanly. MMC data-source outage persists (seventh consecutive session); still single-ticker, not blocking.

### 2026-12-28 — Nightly screener run (session_01WQwb7TXeAwyNUBfQJuto1K, fired 00:05 UTC / 01:05 CET). Not a lesson about a closed trade; a process note. The nightly Markov+momentum+technical screen produced **the same 2 Phase-D survivors for Monday 2026-12-28 pre-market as the 12/25 run: GE (Rank 1, Sharpe +0.616, RSI 60.73, bullish MA stack, +13.6% 1M) and GOOGL (Rank 2, Sharpe +0.605, RSI 56.50, mixed MA stack — MA20<MA50, +7.3% 1M)**. No universe shift (markets were fully closed over the weekend — 12/25 full-close + weekend — so no new bars to move the Markov/momentum/technical numbers). Signals, ranks and gate pass/fail are unchanged bar-for-bar vs 12/25. Alpaca `/v2/account` 200 OK at 00:06 UTC; equity $94,053.80, 100% cash, 0 positions, 0 orders — unchanged vs weekly-review read 12/25 22:10 UTC. Monday 12/28 pre-market owns live re-verification: GE's 12/21–12/23 negative-catalyst cluster will all be **>48h stale** by 09:30 ET so Entry #4 should pass barring fresh weekend news; GOOGL requires (a) MA20 cross above MA50 confirmed live, (b) a specific one-sentence catalyst+timing+invalidation thesis (NOT a repeat of the 2026-06-10 generic "AI exposure" thesis that lost −$330, Patterns #2 + #5), and (c) HIGH confidence. Both candidates still pre-pass the 1:2 R/R gate at default 8% sizing under the 5% stop × 10% target config. **MMC data-source outage persisted** (yahoo + yahoo-direct both 0 bars): sixth consecutive session now, still single-ticker, still not operationally blocking but on the watch list. No shadow-trade rows added (screener is a scanner, not an evaluation routine — shadow rows are market-open Step 6's job). Next shadow +5d review windows: ARM/AVGO on 2026-12-31 end-of-day; TSLA/GE on 2026-12-31 end-of-day.

### 2026-12-25 — Weekly Review (Week 11, 2026-12-21 → 2026-12-25). Not a lesson about a closed trade; a process note at the week boundary. Five session days, **zero trades, zero fills, zero stop-outs, equity unchanged at $94,053.80 across every live read** (Alpaca 200 OK end-to-end once credentials rotated 2026-12-23 11:05 ET). Week 11 is the **11th consecutive closed zero-trade week**. SPY was ~+1% to +2% on a Santa-window tape so the bot underperformed by ~100–200 bps — but zero setups cleared the gates, so NO_TRADE is the correct output, not a strategy miss. Six shadow rows added (ARM/AVGO 12/23 + TSLA/GE 12/24 pre-market and market-open); **zero** rows reached their +5d review this week (first reviews due 2026-12-30 and 2026-12-31). The R/R-gate change on 12/24 (commit `4a21a84`, 8% → 10% minimum target) shifted blockers off the arithmetic R/R gate and back onto signal-quality gates (RSI floor, 48h-catalyst window) as designed. **No rule is currently at ≥3 MISSED WINs — no loosening proposal written to this file** per the shadow-trade protocol. Monday 12/28 carries GE Rank 1 (likely buy if MA stack + RSI headroom + 48h-cluster roll-off all reconfirm live) and GOOGL Rank 2 (provisional; Rule #10 thesis-specificity gate is explicitly active due to the 2026-06-10 historical loss on a generic "AI exposure" thesis). Macro gate (SPY above its own MA20 and MA50) still passes. Next FOMC 2027-01-27; next jobs report 2027-01-08; no major US macro prints the full week of 12/28.

### 2026-12-25 — No trades closed. End-of-day zero-trade day booked on the Christmas full-close; four routines (nightly screener, pre-market, market-open, midday-scan, end-of-day) all fired on schedule and all correctly booked NO_TRADE — equity unchanged at $94,053.80 across every read, 100% cash, 0 positions, 0 orders, Alpaca 200 OK end-to-end. Nightly screener produced Monday 12/28 top 2: **GE (Rank 1, Sharpe +0.616, RSI 60.73, bullish MA stack, +13.6% 1M) and GOOGL (Rank 2, Sharpe +0.605, RSI 56.50, mixed MA stack, +7.3% 1M)**. TSLA dropped out (regime Bull → Sideways), CAT dropped out (same reason), GOOGL newly promoted. Material note for Monday pre-market: GOOGL's **only prior trade (2026-06-10) lost −$330 on MEDIUM confidence with a generic "AI exposure" thesis** (Patroonanalyse Patterns #2 + #5); screener structural pass does **not** override Rule #10 (thesis must be specific), so Monday must produce a specific one-sentence catalyst+timing+invalidation thesis OR this is NO_TRADE. Both candidates pass the 1:2 R/R gate at default 8% sizing under 5% stop × 10% target. Shadow-trade reviews not yet due — ARM/AVGO (2026-12-23 decision) at 2 TDs since decision, next review at 2026-12-31 end-of-day for +5d; TSLA/GE (2026-12-24 decision) at 1 TD. MMC data-source outage persisted on the nightly screener (yahoo + yahoo-direct both failed) — repeat issue now, not operationally blocking (single ticker skipped), but on the watch list if a second ticker starts failing the same way.

### 2026-12-25 — Pre-market routine fired on the Christmas full-close. Not a lesson about a closed trade; a process note. The scheduled pre-market routine (cron `0 9 * * 1-5`) does not exclude Christmas Day, so it fired at 09:02 ET despite the full US market close. Alpaca `/v2/account` returned 200 OK with equity $94,053.80 / 100% cash / 0 positions / 0 orders — same state as end-of-day 2026-12-24. Nightly screener prep from 01:06 CET (GE Rank 1, GOOGL Rank 2) was carried forward to today's research block and journal with full Monday 2026-12-28 sizing pre-computed (both pass 1:2 R/R at default 8% sizing under the 5% stop × 10% target config). Earnings gate: GE ~Jan 19–20 2027 (~17 TDs, PASS), GOOGL ~Feb 3 2027 (~25 TDs, PASS). GE's 12/21–12/23 negative-catalyst cluster (GE9X redesign + DZ Bank Sell + further downgrade) will be >48h old by Monday 09:30 ET so that specific blocker should roll off barring fresh news over the long weekend; Monday pre-market still owns live re-verification. GOOGL's screener "mixed" MA alignment reflects MA20 $282.66 < MA50 $292.46 — the literal Phase D "Price > MA20 AND Price > MA50" passes, but strict bullish MA stack (MA20>MA50) does not yet hold, so Monday must confirm the cross before entry, and Rule #10 (thesis specific) + Pattern #2+#5 history explicitly block a generic "AI exposure" repeat of the 2026-06-10 setup. No shadow-trade rows added today — shadow rows are market-open Step 6's job when a top-3 candidate is actually evaluated for entry, which requires an open market. Step 4 (stop-loss review) trivially passed (no open positions). Macro: SPY $740.23 > MA20 $720.70 > current, SPY > MA50 $736.45 (mixed stack, but Entry #5 passes); SPX down ~6% MTD as of 12/15 per J.P. Morgan 12/22 note — Santa-window-in-progress, not a confirmed downtrend. MMC data-source outage persisted (yahoo + yahoo-direct both failed on MMC); not operationally blocking but now a repeat issue to watch.

### 2026-12-25 — Nightly screener run on the Christmas full-close. Not a lesson about a closed trade; a process note. The nightly Markov+momentum+technical screen (fired 00:06 UTC, 01:06 CET) produced **2 Phase-D survivors for Monday 2026-12-28 pre-market: GE (Rank 1, Sharpe +0.616, RSI 60.7) and GOOGL (Rank 2, Sharpe +0.605, RSI 56.5)**. Material universe shift vs. yesterday: TSLA dropped out (regime Bull→Sideways, signal −0.127); CAT dropped out (regime Bull→Sideways, signal −0.011); GOOGL newly promoted. GOOGL is historically loaded — the only prior GOOGL trade (2026-06-10) lost −$330 on MEDIUM confidence with a generic "AI exposure / large-cap tech" thesis (repeated Patterns #2 and #5). Screener structural pass does not override Entry Criterion #10 ("thesis is specific") or the MEDIUM=NO_TRADE rule. Monday pre-market Step 6 owns the thesis-quality gate for GOOGL; a generic reprise of the 2026-06-10 setup must be blocked by the same rules that would have blocked it then. No positions were open during this run; no shadow-trade rows added (shadow rows are market-open Step 6's job when a top-3 candidate is evaluated for entry). MMC data-source outage persisted across yahoo + yahoo-direct; monitored, not blocking.

### 2026-12-24 — No trades closed. End-of-day zero-trade day booked; NYSE half-day (early close 13:00 ET) with 100% cash, zero open positions and zero open orders across pre-market, market-open and midday. All three routines rejected the same two screener survivors (TSLA RSI 38.34 < 40 floor; GE live 48h negative-catalyst cluster) after commit `4a21a84` raised the minimum profit target to 10% and unblocked the 1:2 R/R gate — blockers are now signal-quality, not an unreachable ceiling. Shadow-trade rows: no +5d / +10d reviews due (ARM/AVGO at 1 TD; today's TSLA/GE at 0 TD). Discipline held on a thin pre-Christmas tape; next session Monday 2026-12-28.

### 2026-12-24 — NO_TRADE market-open. Strategy update (commit 4a21a84, between pre-market and market-open) moved the minimum profit target to **10%** with the 5% hard stop, so the 1:2 R/R gate is now reachable at default sizing. Re-checked both screener survivors at 09:46 ET: TSLA ask $395.47 (RSI 38.34), GE ask $358.54 (RSI 57.71). R/R now passes for both (exactly 1:2.00). New blockers under the market-open Step 4 checklist: **TSLA fails #2 — routine's RSI floor is 40–65, and TSLA RSI 38.34 is below 40** (strategy.md §Entry still allows 35–70, but the routine's checklist is stricter and the task directive is to follow the routine step by step). **GE still fails #3 — same 48h negative-catalyst cluster** (GE9X engine redesign 12/21 + DZ Bank Sell 12/22 + further downgrade 12/23). Pattern note: the R/R-gate pattern (3 consecutive sessions through pre-market) has been resolved by the target bump to 10%; today's new blockers are RSI-floor and 48h-catalyst — unrelated to R/R. Not a lesson about a closed trade; a process note that the strategy change worked as intended and the gates are now selecting on signal quality rather than on an unreachable target.

### 2026-12-24 — NO_TRADE pre-market. Two Phase-D survivors (TSLA Sharpe +0.654, GE +0.648) both fail the 1:2 R/R gate at default 5% stop × 8% minimum target → 1:1.60. GE additionally fails criterion #4 on a 48h negative-catalyst cluster (GE9X engine redesign 12/21 + DZ Bank Sell 12/22 + further downgrade 12/23) despite Korean Air $36B order on 12/19. This is the **third consecutive session** blocked primarily by the R/R Minimum gate (ARM 12/23 carry, TSLA + GE 12/24). Pattern: the gate as currently calibrated (fixed 8% minimum target, 5% stop) blocks every default-sized entry; a tighter stop (<4%) or a thesis-driven higher structural target is required. Not a rule to loosen on one miss — tracking for weekly review per shadow-trade protocol.

### 2026-12-23 — No trades closed. First full post-recovery trading day flat at $94,053.80 across four reads; ARM still fails literal MA alignment + 1:2 R/R gate, AVGO still RSI 71.6 > 70 cap. Discipline held on a holiday-thin, post-PCE binary tape — zero trades is the correct output when zero setups clear the gates.

---

### 2026-11-05 — TSLA: -$491 stop-out, re-entered post-earnings in een dalende trend tijdens 401-outage
**What happened:** Entry 2026-10-07 @ $377.777368, exit 2026-11-05 @ $351.92 (broker GTC stop), 19 shares, P&L **-$491.29**, hold 29 kalenderdagen. Stuksprijs net onder $500 cap. Positie bestond tijdens de Alpaca 401 credential-outage (startdatum onzeker: laatste succesvolle equity-read 2026-10-08, 'Day 14'-log op 2026-10-30, 'Day 34' op 2026-11-30; einde 2026-12-23); de bot heeft 'm nooit live kunnen managen — de broker-stop deed het werk.
**What went wrong:** Entry op 2026-10-07 was een her-ingang vlak voor earnings — post-earnings print op ~2026-10-21 bevestigde zwakte en de positie liep -6.85% tot aan de stop. Primair risicofactor was dat de credentials tijdens de outage verliepen (exacte datum onbekend, ergens tussen 2026-10-08 en 2026-10-27); vanaf dat moment kon de bot niets managen (geen early-weakness check, geen trailing adjustment). Patroon #1 (te laat gestopt — had op dag 3–4 geen live check kunnen draaien), nieuw patroon: **operationele single-point-of-failure** (credential expiry zonder monitoring/alerting).
**Rule change or reminder:** Monitor Alpaca credential-expiry status als een eerste-klas routine-output. Als `/v2/account` 401 teruggeeft, triggert een **push-notificatie binnen 1 handelsdag** naar operator — niet onderdrukken onder "identiek signaal" policy wanneer open posities bestaan. Een stille outage met open posities is per definitie risico, geen routine.

---

### 2026-10-30 — NVDA: -$619 stop-out tijdens 401-outage, hard stop deed wat de bot niet kon
**What happened:** Entry 2026-09-08 @ $224.59 (NVDA #3), exit 2026-10-30 @ $206.373235 (broker GTC hard stop fired op ~$206.62 niveau), 34 shares, P&L **-$619.37**, hold 52 kalenderdagen. Grootste NVDA-verlies van de vier entries; patroon #7 (hetzelfde aandeel te vaak proberen) bevestigd — NVDA realized P&L over 4 entries: -$160 + -$60 + -$625 + -$619 = **-$1,464** totaal.
**What went wrong:** NVDA #3 lesson (2026-09-14) stelde al een 20-handelsdagen cooldown na twee opeenvolgende verliezen op zelfde aandeel. Die cooldown is nog nooit toegepast omdat de credential-outage alle nieuwe entries blokkeerde. De stop firing op 10-30 betekent dat de positie van 9-14 (laatste genoteerde exit) niet dezelfde is — dit was een **vierde** NVDA-entry die nergens gelogd staat in lessons.md. OF de 9-14 lesson beschrijft de verkeerde positie en NVDA-#3 bleef al die tijd open. Reconciliatie-check op volgende sessie: match entry-order van 2026-09-08 tegen performance.md trade history.
**Rule change or reminder:** De 20-dag cooldown op hetzelfde aandeel moet **hardcoded** in `scripts/risk.py` zitten, niet alleen in strategy.md. Een regel die alleen in markdown bestaat, wordt een keer per sessie genegeerd — een regel in de risk-gate kan niet bypass'd worden.

---

### 2026-10-15 — KLAC: -$965 stop-out tijdens 401-outage, grootste verlies van de buitenlandse outage
**What happened:** Entry (datum onbekend uit live orders, performance.md noemt entry $196.79) → exit 2026-10-15 13:36 UTC @ $172.025384 (broker GTC stop), 39 shares, P&L **-$965.82**, verlies -12.58% (voorbij de 8% hard stop — broker trailing fire?). KLAC was gesignaleerd met Form-144 "aggressive pattern of management monetization" op Dec-15 in de pre-market research van 12-23 — dat signaal kwam *nadat* de positie al gesloten was, maar het bevestigt dat de semi-equipment thesis op KLAC fragiel was.
**What went wrong:** Positie ging -12.58% onderuit — dat is **voorbij** de strategie-hard-stop van -8%. Dat betekent ofwel (a) de broker GTC stop stond op een lagere trail-band, of (b) de stop fired bij een gap-down onder stop-price (typisch bij semi-equipment op FY-Q1 guide-miss nieuws). Hoe dan ook: zonder live monitoring kan de bot niet reageren op intraday-verslechtering. Patroon #1 (te laat gestopt) en nieuw patroon: **stop-slippage > 3% voorbij hard stop zonder live monitoring**.
**Rule change or reminder:** GTC stop-loss orders moeten gecontroleerd worden op *hoe strak* ze staan — niet alleen op aanwezigheid. Elke sessie leest `GET /v2/orders?status=open` en logt voor elke positie: `(stop_price, current_price, buffer_pct)`. Als buffer < 2% intraday → verplaats de stop dichter bij de spotprijs (break-even of trailing). Zonder die dagelijkse check doet een GTC stop precies wat hier gebeurde: te wijd staan en te laat vullen.

---

### 2026-10-02 — STX: grootste verlies ooit, MEDIUM confidence, storage buiten AI-kern
**What happened:** Entry 2026-09-24, exit 2026-10-02, 8 shares @ $918.17 → $802.83. P&L: **-$922.72**. Hold: 8 dagen. Gestopt out.
**What went wrong:** MEDIUM confidence, thesis "Hard drive demand, AI data center storage" — generiek en zwak. STX is een legacy storage bedrijf, geen directe AI-speler. Positiegrootte van 8 shares × $918 = $7.345 is enorm voor een MEDIUM confidence trade. De stop had al op dag 2–3 getriggerd moeten zijn bij early weakness. Dit is patroon #1 (te laat gestopt) + patroon #2 (MEDIUM confidence) + patroon #4 (hoge stuksprijs).
**Rule change or reminder:** MEDIUM confidence = NO_TRADE. Geen uitzonderingen. STX had nooit de entry-check mogen passeren.

---

### 2026-10-06 — SNDK: $530 verlies op dure storage-trade, same week als STX
**What happened:** Entry 2026-09-21, exit 2026-10-06, 4 shares @ $1.804.86 → $1.672.29. P&L: **-$530.28**. Hold: 15 dagen. Gestopt out.
**What went wrong:** MEDIUM confidence, thesis "Storage demand, NAND recovery" — net als STX een storage thesis in dezelfde periode. Stuksprijs $1.804 is extreem hoog. 15 dagen vastgehouden terwijl de positie consistent daalde. Early weakness stop op dag 3 had dit moeten beëindigen bij ~-$160 i.p.v. -$530. Patroon #1 + #2 + #4.
**Rule change or reminder:** Bij stuksprijzen boven $500: early weakness stop is verplicht vanaf dag 1, niet optioneel. Nooit twee storage-aandelen tegelijk houden.

---

### 2026-09-14 — MU: -$723 door hoge stuksprijs + sector-concentratie met NVDA
**What happened:** Entry 2026-09-08, exit 2026-09-14, 7 shares @ $1.017.84 → $914.48. P&L: **-$723.54**. Hold: 6 dagen. Gestopt out.
**What went wrong:** MEDIUM confidence, thesis "Memory chip recovery, HBM demand for AI." MU geopend op dezelfde dag als NVDA #3 — twee grote semi-posities tegelijk. Toen semis die week daalden verloor de bot op beide tegelijk (-$625 NVDA + -$723 MU = -$1.349 op één dag). Stuksprijs $1.017: 7 shares = $7.125 risico. Patroon #2 + #3 (sector-concentratie) + #4 (hoge stuksprijs).
**Rule change or reminder:** Nooit twee semis tegelijk openen. Sector-correlatie = geconcentreerd risico. MU had die dag NO_TRADE moeten zijn omdat NVDA al open stond.

---

### 2026-09-14 — NVDA #3: -$625 verlies, derde NVDA-poging in korte tijd
**What happened:** Entry 2026-09-08, exit 2026-09-14, 34 shares @ $229.64 → $211.20. P&L: **-$625.80**. Hold: 6 dagen. Gestopt out.
**What went wrong:** HIGH confidence maar derde NVDA-entry binnen 4 maanden — de bot blijft hetzelfde aandeel proberen zonder te leren. Na NVDA #1 (-$160) en NVDA #2 (-$60) had dit patroon herkend moeten worden. Op dag 6 was de positie al -7.5% — de hard stop van -5% had eerder getriggerd moeten zijn. Patroon #1 (te laat gestopt) + nieuw patroon: hetzelfde aandeel te vaak opnieuw proberen na verlies.
**Rule change or reminder:** Na twee opeenvolgende verliezen op hetzelfde aandeel: cooldown van minimaal 20 handelsdagen voor een nieuwe entry in dat aandeel.

---

### 2026-08-19 — NVDA #2: -$60 verlies, positie bewoog nauwelijks
**What happened:** Entry 2026-08-10, exit 2026-08-19, 35 shares @ $221.86 → $220.15. P&L: **-$59.77**. Hold: 9 dagen. Gestopt out.
**What went wrong:** HIGH confidence, re-entry na NVDA #1 verlies. Positie bewoog in 9 dagen slechts -0.8% — er was geen momentum. De bot stapte in op een aandeel dat still stond. Geen duidelijke catalyst voor het moment van entry. Patroon #6 (geen momentum bij entry).
**Rule change or reminder:** Een trending stock moet al bewegen bij entry. Eis: prijs +2% of meer in de 5 dagen voor entry. Zo niet → wacht of NO_TRADE.

---

### 2026-08-13 — VGK: +$22 winst — enige winner, maar profit te snel genomen
**What happened:** Entry 2026-08-03, exit 2026-08-13, 14 shares @ $90.82 → $92.39. P&L: **+$22.42**. Hold: 10 dagen. Target reached.
**What went wrong / right:** Dit was MEDIUM confidence ("European equity diversification") — dus ook deze winner had eigenlijk NO_TRADE moeten zijn op basis van de nieuwe regels. De winst (+$22) staat tegenover een gemiddeld verlies van -$430: ratio 1:20. VGK bewoog +1.7% — dat is geen echte momentum move. Target te vroeg genomen.
**Rule change or reminder:** Een winner van +1.7% op 10 dagen is onvoldoende. Minimum target is +8% voor een echte exit. Laat winnaars lopen tot de trailing stop of het profit target.

---

### 2026-07-16 — AMD: -$520, langste verliezende trade (24 dagen)
**What happened:** Entry 2026-06-22, exit 2026-07-16, 14 shares @ $546.19 → $509.02. P&L: **-$520.44**. Hold: 24 dagen. Gestopt out.
**What went wrong:** MEDIUM confidence, thesis "Semiconductor recovery, AI GPU exposure" — generiek. AMD daalde consistent over 24 dagen. Early weakness stop op dag 3 had dit beëindigd bij ~-3% (-$229) i.p.v. -$520. Stuksprijs $546 is hoog. Patroon #1 (te laat gestopt) + #2 (MEDIUM confidence) + #4 (hoge stuksprijs).
**Rule change or reminder:** 24 dagen vastgehouden terwijl alles wees op een mislukte trade. Early weakness stop is niet onderhandelbaar. Had dit op dag 3 gesloten: verlies ~$229 i.p.v. $520.

---

### 2026-06-05 — NVDA #1: -$160, te vroeg ingestapt zonder bevestigd momentum
**What happened:** Entry 2026-05-29, exit 2026-06-05, 23 shares @ $215.99 → $209.04. P&L: **-$160.08**. Hold: 7 dagen. Gestopt out.
**What went wrong:** HIGH confidence, thesis "AI chip leader, momentum play." De positie ging direct na entry omlaag — er was geen momentum op het moment van instappen. RSI of MA-check heeft hier niet goed gefilterd. Op dag 3 stond de positie al negatief — early weakness stop had toen al getriggerd moeten zijn. Patroon #6 (geen momentum bij entry) + #1 (te laat gestopt).
**Rule change or reminder:** HIGH confidence beschermt niet tegen een slechte entry-timing. Controleer altijd of de prijs al in beweging is (momentum zichtbaar) voor je instapt.

---

### 2026-06-10 — GOOGL: -$330, grote positie op MEDIUM confidence
**What happened:** Entry 2026-05-22, exit 2026-06-10, 12 shares @ $385.82 → $358.25. P&L: **-$330.84**. Hold: 19 dagen. Gestopt out.
**What went wrong:** MEDIUM confidence, thesis "Large-cap tech, AI exposure" — 12 shares × $385 = $4.629 risico. Dit is de definitie van een te grote positie op te lage confidence. 19 dagen vastgehouden ondanks consistent verlies. Patroon #1 + #2 + de thesis is volledig generiek (patroon #5 straks).
**Rule change or reminder:** Positiegrootte is altijd gekoppeld aan confidence. MEDIUM confidence = geen trade. NOOIT $4.000+ riskeren zonder HIGH confidence en specifieke thesis.

---

### 2026-06-25 — AAPL: -$16, test positie zonder echte thesis
**What happened:** Entry 2026-05-21, exit 2026-06-25, 1 share @ $301.88 → $285.52. P&L: **-$16.36**. Hold: 35 dagen. Gestopt out.
**What went wrong:** MEDIUM confidence, thesis "Initial test position, defensive tech." 35 dagen vastgehouden voor het kleinste verlies van de portfolio. "Test position" is geen geldige reden om een trade te openen — elke trade moet een volwaardige setup zijn. Patroon #2 (MEDIUM confidence) + patroon #1 (35 dagen voor er actie was).
**Rule change or reminder:** Er bestaan geen "test positions." Elke trade volgt exact dezelfde criteria. Als de setup niet sterk genoeg is voor een volwaardige positie, is het geen trade.

---

## Patroonanalyse (na 10 closed trades)

| # | Patroon | Voorkomt in | Fix |
|---|---------|-------------|-----|
| 1 | **Te laat gestopt** | AAPL (35d), GOOGL (19d), AMD (24d), SNDK (15d), STX (8d) | Early weakness stop verplicht dag 1–3 |
| 2 | **MEDIUM confidence trades genomen** | AAPL, GOOGL, AMD, VGK, MU, SNDK, STX (7 van 10!) | Minimum confidence = HIGH, geen uitzonderingen |
| 3 | **Sector-concentratie** | NVDA+MU zelfde dag, STX+SNDK zelfde week | Max 1 semi / 1 storage tegelijk |
| 4 | **Hoge stuksprijs onderschat** | AMD $546, MU $1017, SNDK $1804, STX $918 | Max $500/share OF max 2 shares + verplichte early weakness stop |
| 5 | **Generieke thesis** | AAPL "defensive tech", GOOGL "AI exposure", AMD "semi recovery" | Thesis moet specifieke catalyst + timing bevatten |
| 6 | **Geen momentum bij entry** | NVDA #1, NVDA #2 | Eis +2% prijsbeweging in 5 dagen vóór entry |
| 7 | **Zelfde aandeel te vaak herproberen** | NVDA: 4 entries, 3 verliezen op rij | Cooldown 20 handelsdagen na 2 opeenvolgende verliezen op zelfde aandeel |
| 8 | **Wins te vroeg genomen** | VGK +$22 (slechts +1.7%) vs avg loss -$430 | Minimum profit target 8%, laat winnaars lopen |

**Kernprobleem:** 8 van 10 trades waren MEDIUM confidence. De strategie zei al dat MEDIUM = NO_TRADE, maar de bot negeerde dat consequent.

---

## Niet-genomen trades — Protocol (leren van wat we NIET deden)

De bot leert ook van trades die hij niet nam. Elke NO_TRADE kandidaat komt in `memory/shadow-trades.md`; na 5 en 10 handelsdagen wordt de uitkomst ingevuld (end-of-day Step 7c) en een verdict geschreven.

Regels:
- Beoordeel de **beslissing op dat moment**, niet de uitkomst. Een goede pass kan achteraf een gemiste winst lijken.
- Eén gemiste winst is ruis. Pas een regel pas aan als dezelfde regel **≥3 gemiste winsten** veroorzaakte (zie Rule Scorecard). Dan schrijft de bot een **voorstel** onder "Rule review proposals" — de operator beslist.
- Een GOOD PASS is ook een les: noteer welke regel ons beschermde, zodat we weten welke regels hun geld waard zijn.
- Nooit een trade nemen *omdat* we een winst misten. Dat is revenge trading.

### Rule review proposals

(Leeg. De weekly review voegt hier voorstellen toe wanneer een regel ≥3 gemiste winsten heeft.)

---

## Recurring Reminders

- Always check `heartbeat.json` before trading. If the last routine failed, investigate first.
- Never trade in the first 5 minutes after open (9:30–9:35 AM ET) — spreads are wide and volatility is elevated.
- Earnings weeks are high-risk. Exit positions at least 2 days before scheduled earnings unless thesis explicitly includes an earnings catalyst.
- When SPY is down >1% pre-market, reduce position targets by 50% for that day.
- A journal entry is mandatory even on days with zero trades.
- **After every closed trade: immediately write a new lesson block at the top of the Lessons section.** No exceptions.

---

## Automatisch lessen schrijven — Protocol

Na elke gesloten trade schrijft de bot een nieuwe les bovenaan de Lessons-sectie (onder de horizontale lijn):

```markdown
### YYYY-MM-DD — [SYMBOL]: [één zin wat er gebeurde]
**What happened:** Entry [datum], exit [datum], [shares] shares, entry $[prijs], exit $[prijs], P&L [bedrag], hold [dagen] dagen.
**What went wrong / right:** [Root cause — welk patroon uit de tabel herhaalde zich?]
**Rule change or reminder:** [Één concrete actie die dit de volgende keer voorkomt]
```

Regels:
- Elke winnende trade krijgt ook een les ("wat ging goed en waarom, en lieten we de winst ver genoeg lopen?")
- Elke verliezende trade: zoek de **vroegste waarschuwing** die gemist werd
- Vergelijk altijd met de patroonanalyse-tabel — welk patroon herhaalde zich (nummer vermelden)?
- Update de patroonanalyse-tabel als een nieuw patroon ≥2x voorkomt
