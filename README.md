# 18 SMA Breakout Strategy

Based on the "World Trading Championship" 18 SMA trend-following strategy described
in the source video. Long-only, trend-following breakout system on the daily timeframe.

## Rules

1. Plot an 18-period SMA on the chart.
2. On the daily timeframe, two consecutive candles must close above the 18 SMA.
3. Entry: place a stop order at the high of the 2nd of those two candles — entry
   triggers when that high is broken.
4. Stop loss: most recent confirmed swing low (3-bar pivot low, each side).
5. Exit/target: close the position once a daily candle closes below the 18 SMA
   (no fixed target — it's a trailing trend exit).

## Files

- `strategy/18_sma_breakout.pine` — Pine Script v5 implementation. Paste it into
  TradingView's Pine Editor, add to chart, and open the Strategy Tester tab to
  backtest on any symbol/timeframe directly with real market data.
- `backtest/backtest_18_sma.py` — standalone Python backtester implementing the
  identical rules over any OHLC CSV you provide (`date, open, high, low, close`
  columns). Useful for testing on data exported from your broker/data vendor.
- `backtest/results/` — a real backtest run on ~18.5 years of NIFTY 50 daily
  data: trade log, the OHLC data used, and `SUMMARY.md` with headline metrics
  (174 trades, +98% total return, -20% max drawdown, profit factor 1.45).

## Running the Python backtest

```bash
pip install pandas numpy
python backtest/backtest_18_sma.py path/to/your_ohlc.csv
```

Outputs: number of trades, win rate, average win/loss %, total return %, max
drawdown %, and profit factor, plus a trade log.

## Note on backtest data

Live market data APIs (Yahoo Finance, NSE, Alpha Vantage, etc.) are blocked by
network policy in this environment. Real results in `backtest/results/` were
produced using a public NIFTY 50 daily OHLC dataset pulled from GitHub
(`raw.githubusercontent.com`, which is reachable) — see `SUMMARY.md` for the
source and caveats. For your own symbol:

- **Fastest**: load `strategy/18_sma_breakout.pine` into TradingView and use its
  built-in Strategy Tester — this is also what the original video recommends.
- **Offline**: export daily OHLC for your symbol from your broker/terminal as
  CSV and run it through `backtest_18_sma.py`.
