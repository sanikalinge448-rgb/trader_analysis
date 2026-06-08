#!/usr/bin/env python3
"""
main.py — Run the full Hyperliquid × Fear & Greed analysis pipeline.

Usage:
    python main.py --trader data/hyperliquid_trades.csv --fg data/fear_greed.csv
    python main.py --trader data/hyperliquid_trades.csv --fg data/fear_greed.csv --no-charts
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from src.data_loader import load_trader_data, load_fear_greed, merge_datasets
from src.analysis import (
    pnl_by_sentiment,
    side_by_sentiment,
    top_traders,
    daily_pnl_trend,
    leverage_risk_profile,
    symbol_performance,
    generate_summary,
)


def main():
    parser = argparse.ArgumentParser(description="Hyperliquid × Fear & Greed Analysis")
    parser.add_argument("--trader", required=True, help="Path to Hyperliquid trader CSV")
    parser.add_argument("--fg",     required=True, help="Path to Fear & Greed CSV")
    parser.add_argument("--no-charts", action="store_true", help="Skip chart generation")
    args = parser.parse_args()

    print("━" * 60)
    print("  Hyperliquid Trader × Market Sentiment Analysis")
    print("━" * 60)

    # ── Load ─────────────────────────────────────────────────────────────
    print("\n[1/5] Loading datasets…")
    traders = load_trader_data(args.trader)
    fg      = load_fear_greed(args.fg)
    df      = merge_datasets(traders, fg)
    print(f"      {len(df):,} trades | {df['account'].nunique():,} traders | "
          f"{df['date'].nunique():,} days")

    # ── Analysis ──────────────────────────────────────────────────────────
    print("\n[2/5] Running analysis…")
    summary   = generate_summary(df)
    sentiment = pnl_by_sentiment(df)
    sides     = side_by_sentiment(df)
    top       = top_traders(df)
    daily     = daily_pnl_trend(df)
    lev       = leverage_risk_profile(df)
    symbols   = symbol_performance(df)

    # ── Print insights ─────────────────────────────────────────────────
    print("\n[3/5] Key Insights")
    print("─" * 40)
    for k, v in summary.items():
        print(f"  {k:<35}: {v}")

    print("\n  PnL by Sentiment:")
    print(sentiment.to_string(index=False))

    print("\n  Top 5 Symbols by PnL:")
    print(symbols.head(5).to_string(index=False))

    print("\n  Leverage Risk Profile:")
    print(lev.to_string(index=False))

    # ── Save CSVs ─────────────────────────────────────────────────────
    print("\n[4/5] Saving output tables to outputs/…")
    out = Path("outputs")
    out.mkdir(exist_ok=True)

    sentiment.to_csv(out / "pnl_by_sentiment.csv", index=False)
    top.to_csv(out / "top_traders.csv", index=False)
    daily.to_csv(out / "daily_pnl.csv", index=False)
    lev.to_csv(out / "leverage_risk.csv", index=False)
    symbols.to_csv(out / "symbol_performance.csv", index=False)

    with open(out / "summary.json", "w") as f:
        json.dump(summary, f, indent=2, default=str)

    print("      Saved: pnl_by_sentiment.csv, top_traders.csv, daily_pnl.csv,")
    print("             leverage_risk.csv, symbol_performance.csv, summary.json")

    # ── Charts ────────────────────────────────────────────────────────
    if not args.no_charts:
        print("\n[5/5] Generating charts…")
        from src.visualize import (
            plot_pnl_by_sentiment,
            plot_win_rate_by_sentiment,
            plot_cumulative_pnl,
            plot_top_traders,
            plot_leverage_risk,
        )
        plot_pnl_by_sentiment(sentiment)
        plot_win_rate_by_sentiment(sentiment)
        plot_cumulative_pnl(daily)
        plot_top_traders(top)
        plot_leverage_risk(lev)
        print("      Saved 5 charts to outputs/")
    else:
        print("\n[5/5] Charts skipped (--no-charts).")

    print("\n━" * 60)
    print("  Analysis complete. Check the outputs/ folder.")
    print("━" * 60)


if __name__ == "__main__":
    main()
