# The Energy Shock and Public Debt Dynamics in Germany and France

[简体中文](README.zh-CN.md) · [Full research report](report.md)

This comparative fiscal study examines how Germany and France absorbed the 2022 European energy shock and why their public-debt ratios followed different paths. It combines monthly harmonised inflation with annual general-government accounts from 2019 to 2024, decomposes the change in debt ratios after 2021, and tests how weaker nominal growth alters the primary balance required to stabilise debt.

| Indicator | Germany | France |
| --- | ---: | ---: |
| Peak year-on-year HICP inflation, 2019–2024 | 11.6%, Oct 2022 | 7.3%, Feb 2023 |
| Gross debt, end-2021 → end-2024 | 67.38% → 61.42% of GDP | 112.79% → 112.63% of GDP |
| Nominal gross debt change, end-2021 to end-2024 | +€192.6 billion | +€477.3 billion |
| Primary balance, 2024 | −1.67% of GDP | −3.71% of GDP |
| Debt ratio change in 2024 | −0.41 pp | +3.13 pp |

Nominal GDP growth reduced both debt ratios over 2022–2024. France received a larger denominator effect, but its larger primary deficits, interest bill and different stock-flow adjustments absorbed that advantage. The 2024 rebound in French debt was the clearest sign of that reversal.

![Annual debt-ratio contributions for Germany and France over 2022–2024. Nominal GDP growth pulls both ratios down. France’s rising deficit and a positive stock-flow adjustment more than offset its denominator effect in 2024.](figures/debt-decomposition.png)

## Reproduce the analysis

From the repository root, using Python 3.12:

```bash
python -m pip install -r requirements.txt
python analysis.py
```

The script reads the [archived Eurostat queries](data/sources.md) and rebuilds five CSV tables and two figures offline. It checks monthly panel coverage, the reconciliation of revenue and expenditure with net lending at published precision, and the annual and cumulative debt identities.

- [Annual fiscal accounts](results/annual-fiscal.csv) and [monthly HICP](results/monthly-hicp.csv)
- [Annual debt decomposition](results/debt-decomposition.csv) and [2022–2024 cumulative results](results/window-summary.csv)
- [Debt-stabilisation scenarios](results/stabilization-sensitivity.csv)
