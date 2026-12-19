# Eurostat source extracts

[中文说明](sources.zh-CN.md) · [English report](../report.md) · [中文报告](../report.zh-CN.md)

The four JSON-stat files are Eurostat API responses retrieved on 2 December 2026 (Singapore time). The fiscal responses report an update timestamp of 21 October 2026 at 11:00 +0200. The historical HICP response reports 6 February 2026 at 23:00 +0100. The archived `prc_hicp_manr` series retains the historical ECOICOP classification used for crisis-period releases. All four extracts select Germany (DE) and France (FR).

| Local file | Dataset, codes and units | API query |
| --- | --- | --- |
| [gdp.json](gdp.json) | `gov_10dd_edpt1`, whole economy (S1), GDP at market prices (B1GQ), million euros, 2019–2024 | [GDP extract](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?lang=EN&freq=A&unit=MIO_EUR&sector=S1&na_item=B1GQ&geo=DE&geo=FR&sinceTimePeriod=2019&untilTimePeriod=2024) |
| [government.json](government.json) | `gov_10dd_edpt1`, general government (S13), gross consolidated debt (GD), net lending/borrowing (B9), interest expenditure (D41PAY), million euros, 2019–2024 | [Government extract](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?lang=EN&freq=A&unit=MIO_EUR&sector=S13&na_item=GD&na_item=B9&na_item=D41PAY&geo=DE&geo=FR&sinceTimePeriod=2019&untilTimePeriod=2024) |
| [fiscal-flows.json](fiscal-flows.json) | `gov_10a_main`, general government (S13), total revenue (TR), total expenditure (TE), percentage of GDP (PC_GDP), 2019–2024 | [Revenue and expenditure extract](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_main?lang=EN&freq=A&sector=S13&unit=PC_GDP&na_item=TR&na_item=TE&geo=DE&geo=FR&sinceTimePeriod=2019&untilTimePeriod=2024) |
| [hicp.json](hicp.json) | `prc_hicp_manr`, all items (CP00), annual percentage rate of change (RCH_A), Jan 2019–Dec 2024 | [HICP extract](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_manr?lang=EN&freq=M&unit=RCH_A&coicop=CP00&geo=DE&geo=FR&sinceTimePeriod=2019-01&untilTimePeriod=2024-12) |

The script expands the API dimensions, checks for missing selected values, retains observation flags, and computes ratios and contributions before rounding for CSV export. The CSVs and figures contain calculations derived from the extracts. Eurostat bears no responsibility for these transformations. Live query results may change with future revisions. Source of the underlying observations is Eurostat, European Union. [Eurostat copyright and reuse policy](https://ec.europa.eu/eurostat/help/copyright-notice)

## Derived files

| Output | Contents |
| --- | --- |
| [Annual fiscal accounts](../results/annual-fiscal.csv) | Nominal levels in million euros, fiscal ratios in percent of GDP, and original flags. A blank flag field means the extract supplied no observation flag. |
| [Monthly HICP](../results/monthly-hicp.csv) | All-items HICP year-on-year rate in percent and original flags. |
| [Debt decomposition](../results/debt-decomposition.csv) | Annual nominal GDP growth and effective interest rate in percent. Debt changes and stock-flow adjustments are also given in million euros. Contribution columns are percentage points of GDP and sum to the ratio change before rounding. |
| [Cumulative results](../results/window-summary.csv) | End-2021 and end-2024 ratios, cumulative contributions from 2022–2024, nominal debt change in million euros, and HICP peak within the complete monthly window. |
| [Stabilisation scenarios](../results/stabilization-sensitivity.csv) | Starting debt, nominal growth, the frozen effective interest rate, the required primary balance and the implied ratio change at the observed 2024 primary balance. A positive required balance denotes a surplus. |
| [Cross-country attribution](../results/gap-attribution.csv) | Five factors, three starting years, mean and range of marginal effects in percentage points. |

## Release reconciliation

On 19 December 2026, all four Eurostat API responses matched the archived coordinates, values and flags. The **216 observations** comprise 12 GDP levels, 36 debt, balance and interest observations, 24 revenue and expenditure ratios, and 144 monthly inflation rates. Run [`python verify_sources.py`](../verify_sources.py) from the project root for a fresh comparison. The command leaves archived inputs untouched.

The October 2026 EDP release gives 2024 debt ratios of 61.4% and 112.6% for Germany and France at one decimal place. The report calculates 61.42% and 112.63% from the underlying amounts. The October 2022 inflation release independently prints 11.6% and 7.1% for the same two countries. The French February 2023 peak comes from the full monthly panel.

The five-factor attribution adapts L. S. Shapley (1953), [A Value for n-Person Games](https://doi.org/10.1515/9781400881970-018), in *Contributions to the Theory of Games II*, pp. 307–318. National paths and the choice of replacement factors are specific to this analysis.
