"""
Backtester for the 18 SMA Breakout Strategy.

Rules implemented (mirrors strategy/18_sma_breakout.pine):
  1. Plot 18 SMA.
  2. Two consecutive daily candles must close above the 18 SMA.
  3. Entry: stop order at the high of the 2nd of those candles.
  4. Stop loss: most recent confirmed swing low.
  5. Exit: close goes back below the 18 SMA.

Usage:
    python backtest_18_sma.py path/to/ohlc.csv

CSV must have columns: date, open, high, low, close (any order, case-insensitive).
"""

import sys
import pandas as pd
import numpy as np


def load_ohlc(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    return df[["date", "open", "high", "low", "close"]]


def compute_swing_lows(df: pd.DataFrame, swing_bars: int = 3) -> pd.Series:
    """Most recently confirmed pivot/swing low as of each bar (forward-filled)."""
    low = df["low"]
    n = len(df)
    swing_low = pd.Series(np.nan, index=df.index)
    for i in range(swing_bars, n - swing_bars):
        window = low.iloc[i - swing_bars: i + swing_bars + 1]
        if low.iloc[i] == window.min():
            swing_low.iloc[i + swing_bars] = low.iloc[i]  # confirmed swing_bars later
    return swing_low.ffill()


def run_backtest(df: pd.DataFrame, sma_len: int = 18, swing_bars: int = 3,
                  commission_pct: float = 0.03) -> dict:
    df = df.copy()
    df["sma18"] = df["close"].rolling(sma_len).mean()
    df["swing_low"] = compute_swing_lows(df, swing_bars)

    trades = []
    in_position = False
    entry_price = sl_level = breakout_level = None

    for i in range(2, len(df)):
        row, prev1, prev2 = df.iloc[i], df.iloc[i - 1], df.iloc[i - 2]

        if not in_position:
            pattern_valid = prev1["close"] > prev1["sma18"] and prev2["close"] > prev2["sma18"]
            if pattern_valid and not np.isnan(prev1["sma18"]) and not np.isnan(prev1["swing_low"]):
                breakout_level = prev1["high"]
                sl_level = prev1["swing_low"]
                if row["high"] > breakout_level:
                    entry_price = max(breakout_level, row["open"])
                    in_position = True
                    trade = {"entry_date": row["date"], "entry_price": entry_price, "sl": sl_level}
        else:
            exit_price = exit_reason = None
            if row["low"] <= sl_level:
                exit_price, exit_reason = sl_level, "SL hit"
            elif row["close"] < row["sma18"]:
                exit_price, exit_reason = row["close"], "Below 18 SMA"

            if exit_price is not None:
                gross_pct = (exit_price - entry_price) / entry_price * 100
                net_pct = gross_pct - 2 * commission_pct
                trade.update(exit_date=row["date"], exit_price=exit_price,
                             reason=exit_reason, pnl_pct=net_pct)
                trades.append(trade)
                in_position = False
                entry_price = sl_level = breakout_level = None

    return summarize(trades)


def summarize(trades: list) -> dict:
    if not trades:
        return {"trades": 0}

    df = pd.DataFrame(trades)
    wins = df[df["pnl_pct"] > 0]
    losses = df[df["pnl_pct"] <= 0]

    equity = (1 + df["pnl_pct"] / 100).cumprod()
    running_max = equity.cummax()
    drawdown = (equity - running_max) / running_max

    return {
        "trades": len(df),
        "win_rate_pct": round(len(wins) / len(df) * 100, 2),
        "avg_win_pct": round(wins["pnl_pct"].mean(), 2) if len(wins) else 0,
        "avg_loss_pct": round(losses["pnl_pct"].mean(), 2) if len(losses) else 0,
        "total_return_pct": round((equity.iloc[-1] - 1) * 100, 2),
        "max_drawdown_pct": round(drawdown.min() * 100, 2),
        "profit_factor": round(
            -wins["pnl_pct"].sum() / losses["pnl_pct"].sum(), 2
        ) if losses["pnl_pct"].sum() != 0 else float("inf"),
        "trade_log": df,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)

    data = load_ohlc(sys.argv[1])
    results = run_backtest(data)

    print(f"Trades: {results.get('trades')}")
    for k, v in results.items():
        if k not in ("trades", "trade_log"):
            print(f"{k}: {v}")
    if "trade_log" in results:
        print("\nLast 10 trades:")
        print(results["trade_log"].tail(10).to_string(index=False))
