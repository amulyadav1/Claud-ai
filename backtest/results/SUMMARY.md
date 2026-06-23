# Backtest Results — 18 SMA Breakout Strategy

**Instrument:** NIFTY 50 index (daily)
**Period:** 2007-09-17 to 2026-04-13 (~18.5 years, 4,554 daily candles)
**Data source:** public daily OHLC dataset from the GitHub repo
[`kalilurrahman/NIFTY_50_STOCK_DATA`](https://github.com/kalilurrahman/NIFTY_50_STOCK_DATA)
(`NIFTY50_stock_history.csv`), saved here as
`nifty50_index_daily_2007_2026.csv` for reproducibility. This is third-party
public data, not an exchange-certified feed — treat results as indicative,
not authoritative.
**Rules tested:** see `strategy/18_sma_breakout.pine` — 18 SMA, 2 closes
above it, breakout entry on 2nd candle's high, SL at last confirmed swing low
(3-bar pivot, each side), exit on close back below the 18 SMA.
**Costs assumed:** 0.03% commission per side (0.06% round trip), no slippage modeled.

## Headline numbers

| Metric | Value |
|---|---|
| Total trades | 174 |
| Win rate | 36.78% |
| Avg win | +4.54% |
| Avg loss | -1.83% |
| Profit factor | 1.45 |
| Total return | +98.07% |
| Max drawdown | -20.31% |

## How to reproduce

```bash
pip install pandas numpy
python backtest/backtest_18_sma.py backtest/results/nifty50_index_daily_2007_2026.csv
```

Full trade-by-trade log: `nifty50_trade_log.csv` (174 rows: entry/exit date,
entry/exit price, SL level, exit reason, net P&L %).

## Reading the numbers

- Win rate is low (~37%) but profit factor > 1 because winners run with the
  trend (avg +4.54%) while losers are cut quickly at the swing-low stop
  (avg -1.83%) — typical signature of a trend-following breakout system.
- Max drawdown of -20% over 18 years means this needs to be combined with
  position sizing / risk management; it is not a "set and forget" system on
  its own equity curve.
- This was run on the **index** itself (not directly tradable without
  futures/options); for cash-equity use, re-run the same script against your
  own stock's OHLC CSV — performance will differ per stock.
