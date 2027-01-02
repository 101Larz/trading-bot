"""Deterministic risk check for a proposed buy. Pure arithmetic, read-only: it never places anything.
Limits mirror CLAUDE.md / scripts/risk.py (stop 5%, min target 10%, max position 8%, cash >= 20%, 8 positions, daily loss 3%)."""
from __future__ import annotations

import json

import reader

MAX_POSITION_PCT = 0.08
CASH_RESERVE_PCT = 0.20
STOP_PCT = 0.05
MIN_TARGET_PCT = 0.10
MAX_POSITIONS = 8
DAILY_LOSS_LIMIT_PCT = 0.03


def _portfolio() -> dict:
    raw = reader._read("heartbeat.json")
    h = json.loads(raw.split("\n\n", 1)[1])
    return {
        "equity": float(h["portfolio_value_usd"]),
        "cash": float(h["cash_usd"]),
        "positions": len(h.get("open_positions") or []),
        "day_pnl": float(h.get("day_pnl_usd") or 0.0),
        "as_of": h.get("balance_asof") or h.get("last_run_utc"),
    }


def evaluate(equity: float, cash: float, positions: int, day_pnl: float, symbol: str, shares: float, price: float) -> dict:
    value = shares * price
    pos_pct = value / equity
    cash_after = cash - value
    checks = {
        "position_size": (pos_pct <= MAX_POSITION_PCT, f"{pos_pct:.1%} of portfolio (max {MAX_POSITION_PCT:.0%})"),
        "cash_reserve": (cash_after >= equity * CASH_RESERVE_PCT, f"cash after ${cash_after:,.0f} = {cash_after / equity:.1%} (min {CASH_RESERVE_PCT:.0%})"),
        "max_positions": (positions < MAX_POSITIONS, f"{positions} open, max {MAX_POSITIONS}"),
        "daily_loss": (day_pnl > -equity * DAILY_LOSS_LIMIT_PCT, f"today ${day_pnl:,.0f}, limit -${equity * DAILY_LOSS_LIMIT_PCT:,.0f}"),
    }
    stop = price * (1 - STOP_PCT)
    max_loss = shares * price * STOP_PCT
    return {
        "symbol": symbol.upper(), "shares": shares, "entry_price": price,
        "order_value": round(value, 2), "position_pct": round(pos_pct * 100, 2),
        "stop_price": round(stop, 2), "max_loss_usd": round(max_loss, 2),
        "max_loss_pct_of_portfolio": round(max_loss / equity * 100, 2),
        "min_target_price": round(price * (1 + MIN_TARGET_PCT), 2),
        "checks": {k: {"ok": ok, "detail": d} for k, (ok, d) in checks.items()},
        "all_ok": all(ok for ok, _ in checks.values()),
        "max_shares_by_size": int(equity * MAX_POSITION_PCT // price),
    }


def check_trade(symbol: str, shares: float, price: float) -> str:
    if shares <= 0 or price <= 0:
        return "shares and price must be positive numbers."
    p = _portfolio()
    res = evaluate(p["equity"], p["cash"], p["positions"], p["day_pnl"], symbol, float(shares), float(price))
    res["portfolio_as_of"] = p["as_of"]
    res["source"] = "heartbeat.json + fixed risk limits"
    return json.dumps(res, indent=2)


LIMIT_BUFFER = 0.0025  # buy limit = ask +0.25% (same rule as scripts/risk.py)


def order_ticket(symbol: str, shares: float, ask: float) -> str:
    """A PROPOSAL only: what the bot's safe-buy would place for this ask. Nothing is sent anywhere."""
    if shares <= 0 or ask <= 0:
        return "shares and ask must be positive numbers."
    p = _portfolio()
    limit = round(ask * (1 + LIMIT_BUFFER), 2)
    res = evaluate(p["equity"], p["cash"], p["positions"], p["day_pnl"], symbol, float(shares), limit)
    t = {
        "symbol": res["symbol"], "side": "buy", "type": "limit", "time_in_force": "day",
        "shares": shares, "ask_used": ask, "limit_price": limit,
        "order_value": res["order_value"], "position_pct": res["position_pct"],
        "resting_stop": {"type": "stop (GTC, placed after the fill)", "price": res["stop_price"], "note": "calculated from the limit price; the real stop is 5% below the actual fill price"},
        "min_target_price": res["min_target_price"],
        "max_loss_usd": res["max_loss_usd"], "max_loss_pct_of_portfolio": res["max_loss_pct_of_portfolio"],
        "checks": res["checks"], "all_ok": res["all_ok"], "max_shares_by_size": res["max_shares_by_size"],
        "portfolio_as_of": p["as_of"],
        "status": "PROPOSAL ONLY - nothing was sent to Alpaca",
    }
    return json.dumps(t, indent=2)
