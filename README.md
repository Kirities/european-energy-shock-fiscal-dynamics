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

## Nominal output and the denominator effect

A debt ratio compares an outstanding stock of liabilities with one year's economic output at current prices. If nominal GDP rises, a given debt stock represents a smaller share of output. This arithmetic can dominate the change in debt over a short period. In Germany the denominator effect exceeded the combined contribution of primary deficits and interest by about 3.74 percentage points over three years. In France the corresponding margin was about 1.18 points. Other changes in the debt stock reinforced Germany's decline and absorbed almost all of the remaining French margin.

The distinction between consumer prices and the prices entering nominal output is important here. The harmonised consumer index records prices paid for household purchases, including imported goods. Domestic output also covers investment, public services and exports, with imports deducted in the expenditure account. A sharp increase in imported energy costs can therefore raise household bills while squeezing domestic margins. The peak consumer inflation rate alone does not reveal the growth of the tax base or the change in the denominator of the debt ratio.

The timing of the comparison affects the fiscal interpretation as well. France finished the three-year period close to its starting ratio despite an increase of 3.13 points in the final year. The first two years together must therefore have reduced the ratio by about 3.28 points. Germany's corresponding decline in the first two years was about 5.55 points, followed by another small decline in the final year. An assessment confined to the cumulative endpoints would miss the reversal in France and the marked slowdown in Germany.

## Opening debt and the scale of growth effects

When nominal growth exceeds the effective interest rate, each euro of inherited debt shrinks relative to current output after allowing for the interest it generates. A country starting with more debt receives a larger mechanical reduction in its ratio under the same favourable differential. This explains the negative contribution of France's higher opening ratio in the historical comparison. The same exposure works in the opposite direction if financing costs rise above nominal growth.

The [five-factor calculation](results/gap-attribution.csv) changes the opening debt ratio, growth, financing costs, primary balances and stock-flow adjustments one at a time. Changing growth before replacing the opening debt produces a different intermediate path from changing debt first. Averaging all possible orders distributes these interactions across the factors. The narrow range of primary-balance contributions shows that its historical importance survives the choice of ordering. The result still combines the full range of revenue and spending decisions in the primary accounts. Measuring the specific cost of energy relief would require the underlying programme records.

## Fiscal stabilisation under gradual repricing

The [three-year stress test](results/repricing.csv) starts from the closing debt ratios and primary balances of 2024. It assumes constant nominal growth, no further stock-flow adjustments and a permanent increase of one percentage point in financing costs. In the central illustration, half the remaining gap between the old and new effective rates closes each year. The increase reaching the debt portfolio is therefore 50 basis points in year one, 75 in year two and 87.5 in year three. This lets higher costs reach the budget over several refinancing rounds.

At three percent nominal growth, retaining the original primary balances produces third-year ratios of 65.43% in Germany and 122.59% in France. With no interest shock, the corresponding figures are 64.15% and 120.21%. The additional financing pressure thus accounts for about 1.29 and 2.38 points respectively. Both ratios would already have risen under unchanged rates because the assumed primary deficits exceed the room provided by nominal growth.

An alternative calculation asks how much the primary balance would have to improve each year to finish at the original debt ratio. Under the gradual shock, a constant improvement of 1.34 percentage points of GDP in Germany and 3.33 in France would meet that target. These are annual improvements against the same starting balance. They translate into primary deficits of about 0.33% and 0.39% of GDP respectively throughout the exercise. The annual adjustment does not accumulate into an ever larger required change in the budget balance.

Speed matters alongside the size of the eventual rate change. If the entire shock reaches the portfolio immediately, the necessary annual improvements rise to about 1.52 points in Germany and 3.64 in France. If only one quarter of the remaining gap closes each year, they fall to 1.17 and 3.01 points. A debt manager comparing these paths would want the maturity schedule, the proportion of variable-rate liabilities and the timing of new borrowing. The scenarios isolate the sensitivity to refinancing speed while leaving those country-specific contract details open.

## Reproduce the analysis

From the repository root, using Python 3.14.7:

```bash
python -m pip install -r requirements.txt
python analysis.py
python repricing.py
python -m unittest -v
```

`analysis.py` reads the [archived Eurostat queries](data/sources.md) and rebuilds six CSV tables and three figures offline. It checks monthly panel coverage, the reconciliation of revenue and expenditure with net lending at published precision, and the annual and cumulative debt identities.

- [Annual fiscal accounts](results/annual-fiscal.csv) and [monthly HICP](results/monthly-hicp.csv)
- [Annual debt decomposition](results/debt-decomposition.csv) and [2022–2024 cumulative results](results/window-summary.csv)
- [Debt-stabilisation scenarios](results/stabilization-sensitivity.csv)

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
