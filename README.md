# Pricing & Margin Elasticity Analysis

**Implied price elasticity by category to separate pricing power from volume risk.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: FP&A & Forecasting · Tools: Python, pandas

![Pricing & Margin Elasticity Analysis — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Pricing & Margin Elasticity Analysis — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Key numbers from the sample run

| Metric | Sample value |
|---|---:|
| Segments compared | 7 |
| Weighted-average Price elasticity | 1.1436 |
| Best segment | Category 3 |
| Highest Price elasticity | 1.7307 |
| Weakest segment | Category 7 |
| Lowest Price elasticity | 0.5608 |

> **Insight:** Category 3 leads at 1.73 vs a weighted average of 1.14; Category 7 trails at 0.56.

## The problem it solves
Price increases are approved without evidence of how volume responded last time.

## Approach
1. Compute the headline ratio from two auditable totals — numerator and denominator are both in `outputs/summary.csv`.
2. Rank segments and compare with the weighted average.
3. Quantify the highest-to-lowest gap for follow-up.

## Skills on show — hire me for
This project demonstrates rolling forecasts, driver-based budgets and scenario models — and a forecast your board can challenge line by line, not a spreadsheet that only balances. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Available for freelance/consulting engagements in this area: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python pricing_margin_elasticity_analysis.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (7 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `pricing_margin_elasticity_analysis.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Rules and rates here are documented sample inputs, not your company's policy. Nothing in this repo is tax, audit or investment advice.

---
Related projects: [rolling-forecast-13-week-cashflow](https://github.com/kabilanramachandran/rolling-forecast-13-week-cashflow) · [scenario-planning-revenue-sensitivity](https://github.com/kabilanramachandran/scenario-planning-revenue-sensitivity)
