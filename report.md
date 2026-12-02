# The Energy Shock and Public Debt Dynamics in Germany and France

[中文报告](report.zh-CN.md) · [Repository overview](README.md)

## Abstract

Germany experienced the higher inflation peak during the European energy crisis, yet its public-debt ratio fell by 5.96 percentage points from end-2021 to end-2024. France's ratio fell by just 0.15 points and rebounded by 3.13 points in 2024 alone. Using Eurostat data, this study traces the divergence to differences in primary deficits, interest expenditure, and stock-flow adjustments. Nominal GDP growth reduced the debt ratio in both countries, with a larger cumulative contribution in France. One-year stabilisation scenarios show how the fiscal position inherited from 2024 interacts with slower nominal growth.

## 1. Comparative design

Germany and France shared the ECB's monetary policy, entered the crisis with different energy systems and fiscal positions, and used different tools to cushion retail energy prices. Germany's exposure to Russian natural gas and the importance of nuclear generation in France help explain the choice of cases. The comparison tracks the transfer of pressure from household energy costs to fiscal accounts and then from fiscal flows to the stock of public debt. [IEA, Germany 2020](https://www.iea.org/reports/germany-2020) · [IEA, France 2021](https://www.iea.org/reports/france-2021) · [IMF, Germany 2023 Article IV Consultation](https://www.elibrary.imf.org/view/journals/002/2023/258/article-A001-en.xml)

The 2019–2024 observation window includes a pre-pandemic year, the pandemic fiscal expansion, and the energy shock and subsequent disinflation. End-2021 is the starting stock for the principal debt comparison. The accounting decomposition covers 2022–2024 and the complete annual series is available in the [results](results/debt-decomposition.csv).

## 2. Measurement and accounting

Prices are measured by the all-items Harmonised Index of Consumer Prices (HICP), using Eurostat's published change relative to the same month a year earlier. Fiscal flows and debt use the ESA 2010 general-government sector (S.13). Maastricht debt is consolidated gross debt at nominal value at year end, expressed relative to current-price annual GDP. Net lending/borrowing (B.9) is the overall fiscal balance. Adding interest paid (D.41) gives the primary balance, with a positive value denoting a surplus. B.9 includes capital transactions and differs from government saving in the national accounts. [Data and series definitions](data/sources.md) · [Eurostat EDP methodology](https://ec.europa.eu/eurostat/web/government-finance-statistics/excessive-deficit-procedure)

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

German HICP inflation peaked at 11.6% in October 2022. French inflation reached 7.1% that month, and its sample peak came later, at 7.3% in February 2023. The two peaks therefore differ in timing and magnitude. Both economies moved into disinflation during 2023. [Eurostat, October 2022 HICP release](https://ec.europa.eu/eurostat/en/web/products-euro-indicators/-/2-17112022-ap) · [Monthly data](results/monthly-hicp.csv)

The pandemic set the starting conditions. Germany's debt ratio increased from 58.35% in 2019 to 67.52% in 2020. France's increased from 98.16% to 114.91%. Both deficits narrowed from 2021 to 2022, then widened in 2023 and 2024. Between 2022 and 2024, Germany's expenditure rose from 48.3% to 49.0% of GDP while revenue slipped from 46.5% to 46.2%. In France, spending fell from 58.4% to 57.0% of GDP and revenue fell further, from 53.7% to 51.2%. That combination widened the French deficit despite a lower expenditure share. [Annual fiscal accounts](results/annual-fiscal.csv)

## 4. Why the debt ratios diverged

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

## 5. Debt stabilisation when nominal growth slows

To isolate the growth sensitivity, the one-year scenarios use the end-2024 debt ratio as the starting stock, freeze the effective interest rate at its 2024 value ($r=I_{2024}/D_{2023}$), and set stock-flow adjustments to zero. For nominal GDP growth $g$, the debt-stabilising primary balance is $p^* = d_{2024}(r-g)/(1+g)$ in percent of GDP. Holding the 2024 primary balance constant gives the implied debt-ratio change in the last two columns.

| Assumed nominal GDP growth | Germany: required balance (% GDP) | France: required balance (% GDP) | Germany: implied change (pp) | France: implied change (pp) |
| ---: | ---: | ---: | ---: | ---: |
| 1% | +0.45 | +1.05 | +2.12 | +4.76 |
| 3% | −0.75 | −1.16 | +0.92 | +2.55 |
| 5% | −1.90 | −3.28 | −0.23 | +0.43 |

At 3% nominal growth, both countries would need a stronger primary balance than they recorded in 2024. The gap is 0.92 percentage points of GDP for Germany and 2.55 for France. At 5%, France's 2024 primary deficit still exceeds the stabilising threshold. These are one-year conditional calculations. [Scenario data](results/stabilization-sensitivity.csv)

## 6. Policy choices and fiscal implications

**Energy relief.** Germany's gas and electricity price brakes applied reference prices of €0.12 and €0.40 per kWh to a basic consumption quota for eligible smaller users. France intervened directly in regulated energy prices. A Banque de France simulation estimates that France's tariff-shield measures lowered cumulative HICP inflation by 2.2 percentage points over 2022–2023 relative to its modelled counterfactual. For future relief, compare the distribution of transfers, marginal incentives to conserve energy, and total cost including compensation to suppliers. Britain's £400 Energy Bills Support Scheme reached eligible domestic electricity customers broadly, alongside separate means-tested support. Its programme design illustrates how broad bill credits and targeted transfers can coexist. [German Stability Programme 2023](https://www.bundesfinanzministerium.de/Content/EN/Downloads/Public-Finances/Stability-Programmes/german-stability-programme-2023.pdf?__blob=publicationFile&v=3) · [Banque de France, Bulletin 253/4](https://www.banque-france.fr/system/files/2024-07/824023_BDF253_4_EN_tariff_shield_Vfinale.pdf) · [UK Government, cost-of-living support](https://www.gov.uk/government/publications/cost-of-living-support/cost-of-living-support-factsheet-26-may-2022)

**Refinancing and fiscal oversight.** ECB tightening raised the common deposit facility rate from −0.50% before July 2022 to 4.00% in September 2023. Pass-through to the interest bill depends on debt maturity, indexation and refinancing schedules. Germany's federal audit office reviewed the effects of special funds for defence and crisis support on budget transparency. Consolidated reporting of commitments, actual disbursements and remaining financing needs would make their implications easier to track. For France, multi-year spending reviews and explicit primary-balance targets would make the growth sensitivity visible in annual budgeting. [ECB policy-rate history](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.pl.html) · [Bundesrechnungshof special-funds report](https://bundesrechnungshof.de/berichte/sondervermoegen-des-bundes-und-die-damit-verbundenen-auswirkungen-auf-die-haushaltstransparenz-sowie-die-funktionsfaehigkeit-der-schuldenregel)

**Protection and labour participation.** Germany accounted for 27.8% of EU temporary-protection beneficiaries fleeing Ukraine at end-March 2025. The fiscal implications of reception and integration depend on household needs, participation, taxable earnings and benefit eligibility. Childcare, language instruction and recognition of qualifications are measurable policy levers. Their effects should be evaluated through cohort-level employment, earnings and programme-cost data. [Eurostat temporary-protection release](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250512-1) · [Brücker et al., Ukrainian Refugees in Germany](https://www.diw-berlin.de/de/diw_01.c.983602.de/publikationen/externe_monographien/2022/ukrainian_refugees_in_germany__escape__arrival_and_everyday_life.html)

## 7. Interpretation

The four contributions are accounting quantities. The two-country design cannot isolate how much of the primary deficit came from the war, tariff relief, defence or temporary protection. The analysis uses one archived data vintage, so figures may differ from earlier notifications. The scenario holds interest and fiscal behaviour fixed and is most useful for comparing how baseline growth and the primary position condition debt dynamics.

The central finding is that an energy shock can coincide with a falling debt ratio even while debt and interest bills rise. Germany sustained that decline through 2024, with its pace slowing. In France, weaker nominal growth coincided with a wider deficit and a debt-ratio rebound. The fiscal test for both countries comes as the denominator effect fades and more of the debt stock is refinanced.
