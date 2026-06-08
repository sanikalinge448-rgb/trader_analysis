# Hyperliquid Trader × Market Sentiment Analysis

Explore the relationship between **Bitcoin Fear & Greed Index** and **trader performance** on Hyperliquid. Uncover hidden patterns to drive smarter trading strategies.

---

## Project Structure

```
trader_analysis/
├── src/
│   ├── data_loader.py      # Load & clean both datasets; merge on date
│   ├── analysis.py         # All analysis functions (sentiment, PnL, leverage, symbols)
│   └── visualize.py        # Matplotlib charts saved to outputs/
├── data/                   # Place your CSV files here
│   ├── hyperliquid_trades.csv
│   └── fear_greed.csv
├── outputs/                # Auto-generated charts + CSV exports
├── main.py                 # CLI runner for the full pipeline
├── requirements.txt
└── README.md
```

---

## Setup

```bash
pip install -r requirements.txt
```

Download the datasets from the links provided and place them in the `data/` folder:
- `data/hyperliquid_trades.csv` — Historical Trader Data from Hyperliquid
- `data/fear_greed.csv` — Bitcoin Market Sentiment (Fear & Greed Index)

---

## How to Run

### Full pipeline (analysis + charts)
```bash
python main.py --trader data/hyperliquid_trades.csv --fg data/fear_greed.csv
```

### Analysis only (no charts)
```bash
python main.py --trader data/hyperliquid_trades.csv --fg data/fear_greed.csv --no-charts
```

---

## Outputs

All outputs are saved to `outputs/`:

| File | Description |
|------|-------------|
| `summary.json` | Headline KPIs: total PnL, win rate, best sentiment, top symbol |
| `pnl_by_sentiment.csv` | Mean/total PnL and win rate per sentiment class |
| `top_traders.csv` | Top 10 traders by PnL with leverage and win rate |
| `daily_pnl.csv` | Daily aggregate PnL with cumulative series |
| `leverage_risk.csv` | PnL and win rate bucketed by leverage level |
| `symbol_performance.csv` | Performance breakdown per trading pair |
| `pnl_by_sentiment.png` | Bar chart: mean PnL per sentiment regime |
| `win_rate_by_sentiment.png` | Bar chart: win rate per sentiment regime |
| `cumulative_pnl.png` | Time series: cumulative PnL shaded by sentiment |
| `top_traders.png` | Horizontal bar: top 10 traders by total PnL |
| `leverage_risk.png` | Side-by-side: mean PnL and win rate by leverage bucket |

---

## Key Analyses Performed

1. **Sentiment vs. Performance** — Does trading in Fear or Greed periods lead to better PnL and win rates?
2. **Long/Short Bias** — How does crowd positioning shift across sentiment regimes?
3. **Top Trader Profiles** — Identify the most profitable traders and their leverage/symbol preferences.
4. **Leverage Risk** — High-leverage trades: do they outperform or destroy capital?
5. **Symbol Breakdown** — Which perpetuals generate the most alpha?
6. **Temporal Trends** — Cumulative PnL over time with sentiment context.

---

## Assumptions

- Trades without a matched sentiment date are excluded from sentiment-based analyses (left join).
- `closedPnL` is assumed to be in USDT.
- Timestamps in the Hyperliquid dataset may be epoch milliseconds or ISO strings — both are handled automatically.
- `leverage` column is assumed to be numeric; missing values are coerced to NaN and excluded from leverage analysis.
