#!/usr/bin/env python3
"""Pricing & Margin Elasticity Analysis

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python pricing_margin_elasticity_analysis.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Pricing & Margin Elasticity Analysis", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_pricing_margin_elasticity_analysis():
    df = load_data()

    df["price_elasticity"] = df["volume_change_pct"] / df["price_change_pct"] * 1
    if "revenue_aed" in df.columns:
        df["revenue_per_price_point_aed_m"] = df["revenue_aed"] / df["price_change_pct"] / 1000000
    df = df.sort_values("price_elasticity", ascending=False)
    weighted = df["volume_change_pct"].sum() / df["price_change_pct"].sum() * 1
    best, worst = df.iloc[0], df.iloc[-1]
    metrics = {
        "Segments compared": int(len(df)),
        "Weighted-average Price elasticity": round(float(weighted), 4),
        "Best segment": str(best["category"]),
        "Highest Price elasticity": round(float(best["price_elasticity"]), 4),
        "Weakest segment": str(worst["category"]),
        "Lowest Price elasticity": round(float(worst["price_elasticity"]), 4),
        "Price elasticity range": round(float(best["price_elasticity"] - worst["price_elasticity"]), 4),
        "Segments above weighted average": int((df["price_elasticity"] > weighted).sum()),
        "Total volume_change_pct": round(float(df["volume_change_pct"].sum()), 2),
        "Total price_change_pct": round(float(df["price_change_pct"].sum()), 2),
    }
    cols = ["category", "volume_change_pct", "price_change_pct", "price_elasticity"] + (["revenue_per_price_point_aed_m"] if "revenue_per_price_point_aed_m" in df.columns else [])
    summary = df[cols].round(4)
    notes = [
        f"{best['category']} leads at {best['price_elasticity']:.2f} vs a weighted average of {weighted:.2f}; {worst['category']} trails at {worst['price_elasticity']:.2f}.",
        "Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.",
        "Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_pricing_margin_elasticity_analysis()
    write_outputs(_metrics, _summary, _notes)
