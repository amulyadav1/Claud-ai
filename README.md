# 18 SMA Breakout Strategy

Based on the "World Trading Championship" 18 SMA trend-following strategy described
in the source video. Long-only, trend-following breakout system on the daily timeframe.

## Rules

1. Plot an 18-period SMA on the chart.
2. On the daily timeframe, two consecutive candles must close above the 18 SMA.
3. Entry: place a stop order at the high of the 2nd of those two candles — entry
   triggers when that high is broken.
4. Stop loss: low of the candle immediately preceding the 2-candle pattern.
5. Exit/target: close the position once a daily candle closes below the 18 SMA
   (no fixed target — it's a trailing trend exit).

## Files

- `strategy/18_sma_breakout.pine` — Pine Script v5 implementation. Paste it into
  TradingView's Pine Editor, add to chart, and open the Strategy Tester tab to
  backtest on any symbol/timeframe directly with real market data.
- `backtest/backtest_18_sma.py` — standalone Python backtester implementing the
  identical rules over any OHLC CSV you provide (`date, open, high, low, close`
  columns). Useful for testing on data exported from your broker/data vendor.

## Running the Python backtest

```bash
pip install pandas numpy
python backtest/backtest_18_sma.py path/to/your_ohlc.csv
```

Outputs: number of trades, win rate, average win/loss %, total return %, max
drawdown %, and profit factor, plus a trade log.

## Note on backtest data

This environment has no live market data access (Yahoo Finance and similar
endpoints are blocked by network policy here), so no real-symbol backtest
numbers are bundled in this repo. Two ways to get real results:

- **Fastest**: load `strategy/18_sma_breakout.pine` into TradingView and use its
  built-in Strategy Tester — this is also what the original video recommends.
- **Offline**: export daily OHLC for your symbol from your broker/terminal as
  CSV and run it through `backtest_18_sma.py`.

The Python backtester was sanity-checked against synthetic random-walk OHLC data
to confirm the entry/SL/exit logic runs correctly end-to-end; those numbers are
not indicative of real performance on any actual instrument.
