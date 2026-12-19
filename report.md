# The Energy Shock and Public Debt Dynamics in Germany and France

*A five-factor decomposition of debt trajectories and fiscal stabilisation, 2019–2024*

[中文报告](report.zh-CN.md) · [Repository overview](README.md)

**Keywords**  Debt dynamics · Shapley decomposition · Primary balance

## Abstract

Germany’s debt ratio fell 5.96 percentage points between end-2021 and end-2024, compared with 0.15 in France. Reconstructing both paths from Eurostat accounts reveals two opposing forces. France’s larger primary deficits widened the gap by 5.70 points, while its higher opening debt ratio magnified the effect of nominal growth relative to interest rates and narrowed the gap by 4.86 points. A five-factor Shapley decomposition separates these channels across three observation windows. At 3% nominal growth, the 2024 primary balances fall short of debt stabilisation by 0.92 points of GDP in Germany and 2.55 in France.

## 1. Comparative design

Germany and France shared the ECB's monetary policy, entered the crisis with different energy systems and fiscal positions, and used different tools to cushion retail energy prices. Germany's exposure to Russian natural gas and the importance of nuclear generation in France help explain the choice of cases. The comparison tracks the transfer of pressure from household energy costs to fiscal accounts and then from fiscal flows to the stock of public debt. [IEA, Germany 2020](https://www.iea.org/reports/germany-2020) · [IEA, France 2021](https://www.iea.org/reports/france-2021) · [IMF, Germany 2023 Article IV Consultation](https://doi.org/10.5089/9798400245077.002) [IMF, Germany 2022 Article IV, §3](https://www.elibrary.imf.org/view/journals/002/2022/229/article-A001-en.xml)

The 2019–2024 observation window includes a pre-pandemic year, the pandemic fiscal expansion, and the energy shock and subsequent disinflation. End-2021 is the starting stock for the principal debt comparison. The accounting decomposition covers 2022–2024 and the complete annual series is available in the [results](results/debt-decomposition.csv).

## 2. Measurement and accounting

Prices are measured by the all-items Harmonised Index of Consumer Prices (HICP), using Eurostat's published change relative to the same month a year earlier. Fiscal flows and debt use the ESA 2010 general-government sector (S.13). Maastricht debt is consolidated gross debt at nominal value at year end, expressed relative to current-price annual GDP. Net lending/borrowing (B.9) is the overall fiscal balance. Adding interest paid (D.41) gives the primary balance, with a positive value denoting a surplus. B.9 includes capital transactions and differs from government saving in the national accounts. [Data and series definitions](data/sources.md) · [Eurostat EDP methodology](https://ec.europa.eu/eurostat/web/government-finance-statistics/excessive-deficit-procedure) · [Eurostat debt definition](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary%3AGeneral_government_debt)

Let $D_t$ be year-end debt, $Y_t$ nominal GDP, $B_t$ net lending, $I_t$ interest expenditure, and $g_t=Y_t/Y_{t-1}-1$ nominal GDP growth. The stock-flow adjustment is $S_t=D_t-D_{t-1}+B_t$. In percentage points of GDP, the annual identity is

$$
d_t-d_{t-1}
= -100\frac{B_t+I_t}{Y_t}
+100\frac{I_t}{Y_t}
-\frac{g_t}{1+g_t}d_{t-1}
+100\frac{S_t}{Y_t},
\qquad d_t=100\frac{D_t}{Y_t}.
$$

The first term is positive for a primary deficit. The second is the current interest bill. The third is the denominator effect of nominal GDP growth. The fourth captures changes in debt outside net borrowing, including financial transactions, valuation effects and other adjustments. The residual is calculated from the published stock and flows. Annual contributions sum to the end-to-end change. HICP measures consumer prices, while the GDP denominator reflects real output and the prices of domestic production. [Eurostat, stock-flow adjustment, October 2026 notification](https://ec.europa.eu/eurostat/documents/d/government-finance-statistics/edp-notif-2026-oct-sfa)

## 3. The inflation and fiscal trajectories

![Monthly HICP inflation and annual gross public debt and fiscal balances for Germany and France from 2019 to 2024. German inflation peaks earlier and higher, and French debt rebounds in 2024.](figures/macroeconomic-trajectories.png)

**Figure 1.** Monthly year-on-year HICP inflation and annual general-government debt and balance. The shaded month marks the start of Russia's full-scale invasion of Ukraine. Inflation had already accelerated by then.

German HICP inflation peaked at 11.6% in October 2022. French inflation reached 7.1% that month, and its sample peak came later, at 7.3% in February 2023. The two peaks therefore differ in timing and magnitude. Both economies moved into disinflation during 2023. [Eurostat, October 2022 HICP release](https://ec.europa.eu/eurostat/documents/2995521/15265521/2-17112022-AP-EN.pdf/) · [Monthly data](results/monthly-hicp.csv)

The pandemic set the starting conditions. Germany's debt ratio increased from 58.35% in 2019 to 67.52% in 2020. France's increased from 98.16% to 114.91%. Both deficits narrowed from 2021 to 2022, then widened in 2023 and 2024. Between 2022 and 2024, Germany's expenditure rose from 48.3% to 49.0% of GDP while revenue slipped from 46.5% to 46.2%. In France, spending fell from 58.4% to 57.0% of GDP and revenue fell further, from 53.7% to 51.2%. That combination widened the French deficit despite a lower expenditure share. [Annual fiscal accounts](results/annual-fiscal.csv)

## 4. Contributions to changes in the debt ratio

| Cumulative contribution, 2022–2024 (percentage points) | Germany | France |
| --- | ---: | ---: |
| Primary balance | +4.18 | +10.01 |
| Interest expenditure | +2.62 | +5.85 |
| Nominal GDP growth | −10.54 | −17.05 |
| Stock-flow adjustment | −2.22 | +1.03 |
| **Change in gross debt ratio** | **−5.96** | **−0.15** |

![Annual contributions of primary balance, interest, nominal GDP growth and stock-flow adjustments to the two countries' debt ratios.](figures/debt-decomposition.png)

**Figure 2.** The stacked bars show the upward and downward contributions. Diamonds mark the net annual change. Displayed values may differ from their sums due to rounding.

Nominal debt increased by €192.6 billion in Germany and €477.3 billion in France over 2022–2024. For Germany, nominal growth alone outweighed the cumulative primary deficit and interest expenditure. Negative stock-flow adjustments brought the ratio down further. France's larger starting debt stock amplified the denominator effect, but the cumulative primary deficit and interest contribution reached 15.87 percentage points. Adding the positive stock-flow adjustment left the end-2024 ratio close to its end-2021 level. [Cumulative results](results/window-summary.csv)

The similar French endpoints conceal a turning point. In 2024, a 3.71-point primary deficit contribution, 2.05 points of interest, and a 1.15-point stock-flow adjustment pushed debt upward. Nominal GDP growth offset only 3.78 points. Germany's ratio fell by 0.41 points in 2024, with a 1.27-point downward stock-flow adjustment helping offset its weaker denominator effect. [Annual decomposition](results/debt-decomposition.csv) · [Eurostat, October 2026 EDP notification](https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-21102026-ap)

### 4.1 Separating the growth path from the debt inherited in 2021

The annual accounts give France a 6.51-point advantage from nominal GDP growth. Yet a given growth rate cuts more points from a larger opening debt ratio. To isolate these two channels, the analysis reconstructs each country's debt path from five inputs. With effective interest and nominal growth in decimal units, a positive primary deficit $p_t$ and the stock-flow adjustment $a_t$ both measured in points of GDP, the recursion is

$$
d_t = d_{t-1}\frac{1+i_t}{1+g_t}+p_t+a_t.
$$

The outcome is the change from the opening ratio to 2024. Starting with Germany, replace the initial debt ratio and the four entire annual series, one at a time, with their French counterparts. A Shapley decomposition averages each replacement's marginal effect over all $5!=120$ orders. The [implementation](attribution.py) evaluates 32 distinct combinations. A [separate test](test_attribution.py) enumerates every order. This procedure distributes interactions across inputs while keeping the timing of each national series intact. [Shapley (1953), pp. 307–318](https://doi.org/10.1515/9781400881970-018)

![Primary deficits and stock-flow adjustments widen the gap. The higher French opening debt ratio offsets 4.86 points.](figures/gap-attribution.png)

**The opening stock changes the interpretation.** With all other inputs held at German values, switching to French growth adds 0.56 points. Across all replacement orders the mean is 0.74 points. France grew more slowly in nominal terms in 2022 (5.82% versus 8.01%) but faster in 2023 and 2024, explaining the sign reversal in shorter windows. Replacing the opening debt ratio subtracts 4.86 points because nominal growth exceeded the effective interest rate in each year in both countries. For fixed rates and growth, each extra point of opening debt changes the cumulative movement by $\prod_t [(1+i_t)/(1+g_t)]-1$. That multiplier is negative under every combination of the two countries’ rate and growth histories. France’s primary deficits add 5.70 points, stock-flow adjustments 3.23 and effective interest rates 0.99. Together the five unrounded contributions reconcile to the 5.81-point gap.

| Base year to end-2024 | Gap | Opening debt | Interest rate | Growth | Primary deficit | Stock-flow |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 5.81 | −4.86 | 0.99 | 0.74 | 5.70 | 3.23 |
| 2022 | 3.92 | −2.79 | 0.45 | −0.92 | 4.13 | 3.05 |
| 2023 | 3.54 | −0.69 | 0.16 | −0.39 | 2.04 | 2.42 |

All entries are percentage points, France minus Germany. Moving the start forward one year reverses the growth contribution. Primary deficits and stock-flow adjustments widen the gap in every window, with stock-flow adjustments taking the lead in 2024. The lines in the figure show sensitivity to replacement order. For primary deficits that range is just 5.68–5.72 points. The exercise holds the other paths fixed at each swap, so it measures accounting exposure without modelling how governments or bond markets would react. [Window estimates and single-factor swaps](results/gap-attribution.csv)

## 5. Debt stabilisation when nominal growth slows

To isolate the growth sensitivity, the one-year scenarios use the end-2024 debt ratio as the starting stock, freeze the effective interest rate at its 2024 value ($r=I_{2024}/D_{2023}$), and set stock-flow adjustments to zero. For nominal GDP growth $g$, the debt-stabilising primary balance is $b^* = d_{2024}(r-g)/(1+g)$ in percent of GDP. Holding the 2024 primary balance constant gives the implied debt-ratio change in the last two columns.

| Assumed nominal GDP growth | Germany: required balance (% GDP) | France: required balance (% GDP) | Germany: implied change (pp) | France: implied change (pp) |
| ---: | ---: | ---: | ---: | ---: |
| 1% | +0.45 | +1.05 | +2.12 | +4.76 |
| 3% | −0.75 | −1.16 | +0.92 | +2.55 |
| 5% | −1.90 | −3.28 | −0.23 | +0.43 |

At 3% nominal growth, both countries would need a stronger primary balance than they recorded in 2024. The gap is 0.92 percentage points of GDP for Germany and 2.55 for France. At 5%, France's 2024 primary deficit still exceeds the stabilising threshold. These are one-year conditional calculations. [Scenario data](results/stabilization-sensitivity.csv)

### 5.1 Nominal growth required for debt stabilisation

The same debt identity can be solved for the growth rate that would keep the debt ratio constant. Write d for opening debt as a share of GDP, b for the primary surplus on the same scale and i for the effective interest rate in decimal units. With zero stock-flow adjustment, the threshold is (id − b) / (d + b). Holding 2024 balances and rates fixed gives 4.59% for Germany and 5.41% for France. The 5% scenario falls between these thresholds, which explains why the two debt ratios move in opposite directions at that growth rate. [Underlying estimates](results/stabilization-sensitivity.csv)

## 6. Policy choices and fiscal implications

**Energy relief.** Germany's gas and electricity price brakes applied reference prices of €0.12 and €0.40 per kWh to a basic consumption quota for eligible smaller users. France intervened directly in regulated energy prices. A Banque de France simulation estimates that France's tariff-shield measures lowered cumulative HICP inflation by 2.2 percentage points over 2022–2023 relative to its modelled counterfactual. For future relief, compare the distribution of transfers, marginal incentives to conserve energy, and total cost including compensation to suppliers. Britain's £400 Energy Bills Support Scheme reached eligible domestic electricity customers broadly, alongside separate means-tested support. Its programme design illustrates how broad bill credits and targeted transfers can coexist. [German Stability Programme 2023](https://www.bundesfinanzministerium.de/Content/EN/Downloads/Public-Finances/Stability-Programmes/german-stability-programme-2023.pdf?__blob=publicationFile&v=2#page=27) · [Banque de France, Bulletin 253/4](https://www.banque-france.fr/system/files/2024-07/824023_BDF253_4_EN_tariff_shield_Vfinale.pdf) · [UK Government, cost-of-living support](https://www.gov.uk/government/publications/cost-of-living-support/cost-of-living-support-factsheet-26-may-2022)

**Refinancing and fiscal oversight.** ECB tightening raised the common deposit facility rate from −0.50% before July 2022 to 4.00% in September 2023. Pass-through to the interest bill depends on debt maturity, indexation and refinancing schedules. Germany's federal audit office reviewed the effects of special funds for defence and crisis support on budget transparency. Consolidated reporting of commitments, actual disbursements and remaining financing needs would make their implications easier to track. For France, multi-year spending reviews and explicit primary-balance targets would make the growth sensitivity visible in annual budgeting. [ECB policy-rate history](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.pl.html) · [Bundesrechnungshof special-funds report](https://bundesrechnungshof.de/berichte/sondervermoegen-des-bundes-und-die-damit-verbundenen-auswirkungen-auf-die-haushaltstransparenz-sowie-die-funktionsfaehigkeit-der-schuldenregel)

**Protection and labour participation.** Germany accounted for 27.8% of EU temporary-protection beneficiaries fleeing Ukraine at end-March 2025. The fiscal implications of reception and integration depend on household needs, participation, taxable earnings and benefit eligibility. Childcare, language instruction and recognition of qualifications are measurable policy levers. Their effects should be evaluated through cohort-level employment, earnings and programme-cost data. [Eurostat temporary-protection release](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250512-1) · [Brücker et al., Ukrainian Refugees in Germany](https://www.diw-berlin.de/de/diw_01.c.983602.de/publikationen/externe_monographien/2022/ukrainian_refugees_in_germany__escape__arrival_and_everyday_life.html)

## 7. Debt dynamics as nominal growth slows

At 5% nominal GDP growth, keeping the 2024 primary balances and effective interest rates fixed would reduce Germany’s debt ratio by 0.23 percentage points over one year and raise France’s by 0.43 points. At 1% growth both ratios would rise, by 2.12 and 4.76 points respectively. France’s larger initial debt stock makes its ratio more sensitive to the same change in growth.

The fiscal accounts capture the combined cost of energy relief, defence, temporary protection and other spending. Identifying each programme’s contribution to the deficit would require separate expenditure records and a benchmark for spending in its absence. All annual comparisons use the same archived Eurostat release.
