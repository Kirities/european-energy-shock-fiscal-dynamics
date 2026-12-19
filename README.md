# The Energy Shock and Public Debt Dynamics in Germany and France

*A five-factor decomposition of debt trajectories and fiscal stabilisation, 2019–2024*

[简体中文](README.zh-CN.md) · [Full research report](report.md) · [Python analysis](analysis.py)

Germany and France faced a common monetary policy during the European energy crisis. They entered it with different debt stocks. This comparison combines monthly inflation with annual fiscal accounts and uses a five-factor decomposition to distinguish the effect of inherited debt from subsequent growth, interest costs and budget decisions.

![A 5.81 percentage point gap in the change in debt ratios](overview.svg)

[Figure data](results/gap-attribution.csv) · [Figure code](tools/render_overview.py)

## Inflation and fiscal balances

Germany recorded the higher inflation peak during the European energy crisis. Yet from the end of 2021 to the end of 2024, its public debt fell by 5.96 percentage points of GDP while France’s fell by just 0.15 points. Nominal debt rose in both countries. The accounting comparison separates the effect of GDP growth from changes in the debt stock.

| Indicator | Germany | France |
| --- | ---: | ---: |
| Peak year-on-year HICP inflation, 2019–2024 | 11.6%, Oct 2022 | 7.3%, Feb 2023 |
| Gross debt, end-2021 → end-2024 | 67.38% → 61.42% of GDP | 112.79% → 112.63% of GDP |
| Nominal gross debt change, end-2021 to end-2024 | +€192.6 billion | +€477.3 billion |
| Primary balance, 2024 | −1.67% of GDP | −3.71% of GDP |
| Debt ratio change in 2024 | −0.41 pp | +3.13 pp |

Nominal GDP growth reduced France’s debt ratio by 17.05 percentage points over three years, compared with 10.54 points in Germany. Primary deficits and interest added back 15.87 points in France and 6.80 in Germany. Stock-flow adjustments widened the gap further, adding 1.03 points in France and subtracting 2.22 in Germany.

![Annual debt-ratio contributions for Germany and France over 2022–2024. Nominal GDP growth pulls both ratios down. France’s rising deficit and a positive stock-flow adjustment more than offset its denominator effect in 2024.](figures/debt-decomposition.png)

### The role of inherited debt

Across all 120 orders of a [five-factor decomposition](results/gap-attribution.csv), France’s primary deficits widen the gap by 5.68–5.72 points. Its higher opening debt ratio offsets 4.86 points on average. [See the attribution chart](figures/gap-attribution.png).

## Reproduce the analysis

From the repository root, using Python 3.14.7:

```bash
python -m pip install -r requirements.txt
python analysis.py
python -m unittest -v
```

The script reads the [archived Eurostat queries](data/sources.md) and rebuilds six CSV tables and three figures offline. It checks monthly panel coverage, the reconciliation of revenue and expenditure with net lending at published precision, and the annual and cumulative debt identities.

- [Annual fiscal accounts](results/annual-fiscal.csv) and [monthly HICP](results/monthly-hicp.csv)
- [Annual debt decomposition](results/debt-decomposition.csv) and [2022–2024 cumulative results](results/window-summary.csv)
- [Debt-stabilisation scenarios](results/stabilization-sensitivity.csv)

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
