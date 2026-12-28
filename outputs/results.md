# Results — Pricing & Margin Elasticity Analysis

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Segments compared:** 7
- **Weighted-average Price elasticity:** 1.1436
- **Best segment:** Category 3
- **Highest Price elasticity:** 1.7307
- **Weakest segment:** Category 7
- **Lowest Price elasticity:** 0.5608
- **Price elasticity range:** 1.17
- **Segments above weighted average:** 4
- **Total volume_change_pct:** 170.36
- **Total price_change_pct:** 148.97

## Interpretation

- Category 3 leads at 1.73 vs a weighted average of 1.14; Category 7 trails at 0.56.
- Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.
- Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.

Full detail: `outputs/summary.csv`.
