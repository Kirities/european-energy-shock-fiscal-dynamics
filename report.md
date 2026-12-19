# The Energy Shock and Public Debt Dynamics in Germany and France

*A five-factor decomposition of debt trajectories and fiscal stabilisation, 2019–2024*

[中文报告](report.zh-CN.md) · [Repository overview](README.md)

**Keywords**  Debt dynamics · Shapley decomposition · Primary balance

## Abstract

Germany’s debt ratio fell 5.96 percentage points between end-2021 and end-2024, compared with 0.15 in France. Reconstructing both paths from Eurostat accounts reveals two opposing forces. France’s larger primary deficits widened the gap by 5.70 points, while its higher opening debt ratio magnified the effect of nominal growth relative to interest rates and narrowed the gap by 4.86 points. A five-factor Shapley decomposition separates these channels across three observation windows. At 3% nominal growth, the 2024 primary balances fall short of debt stabilisation by 0.92 points of GDP in Germany and 2.55 in France.

## 1. Comparative design

Germany and France shared the ECB's monetary policy, entered the crisis with different energy systems and fiscal positions, and used different tools to cushion retail energy prices. Germany's exposure to Russian natural gas and the importance of nuclear generation in France help explain the choice of cases. The comparison tracks the transfer of pressure from household energy costs to fiscal accounts and then from fiscal flows to the stock of public debt. [IEA, Germany 2020](https://www.iea.org/reports/germany-2020) · [IEA, France 2021](https://www.iea.org/reports/france-2021) · [IMF, Germany 2023 Article IV Consultation](https://doi.org/10.5089/9798400245077.002) [IMF, Germany 2022 Article IV, §3](https://www.elibrary.imf.org/view/journals/002/2022/229/article-A001-en.xml)

The 2019–2024 observation window includes a pre-pandemic year, the pandemic fiscal expansion, and the energy shock and subsequent disinflation. End-2021 is the starting stock for the principal debt comparison. The accounting decomposition covers 2022–2024 and the complete annual series is available in the [results](results/debt-decomposition.csv).

### 1.1 The transmission from household bills to sovereign debt

An imported energy shock reaches the public accounts through several routes. A household may pay a higher tariff, receive compensation or face a price limited by regulation. A supplier may absorb part of the cost or acquire a claim on the state. Government may record lower tax receipts, a subsidy, a transfer or a financial transaction. The same reduction in a household's energy bill can therefore appear in different parts of the accounts. Tracking the published price index alone would give an incomplete measure of how the loss of purchasing power was distributed.

Consider two stylised responses to a wholesale price increase. A fixed transfer leaves the marginal cost of an additional unit of energy visible to the household. Its value relative to the bill depends on consumption. A unit subsidy lowers the observed price on eligible purchases and makes the fiscal bill sensitive to the volume consumed. A credit calculated from a historical quantity can combine elements of both. Under a fixed reference quantity, conserving another unit can still save the current retail price. The distinction between the average bill and the price of the next unit is central to assessing both distribution and incentives. The [ECB review of energy support](https://www.ecb.europa.eu/pub/pdf/scpops/ecb.op371.en.pdf#page=37) distinguishes measures with a direct price effect from channels operating through income.

This sequence suggests three separate empirical comparisons. The timing and duration of consumer inflation describe the pressure recorded at the point of purchase. The primary balance measures how all non-interest revenue and expenditure came together in the same fiscal year. The debt ratio records how that balance, interest payments and transactions outside the deficit interacted with nominal output. Each comparison has a different counterfactual. Estimating prices without relief requires a model of tariff setting. Measuring the budget cost of a programme requires records of payments and foregone revenue. Reconciling debt movements requires a stock-flow identity. Only the last comparison can be completed from fiscal aggregates alone.

### 1.2 Case selection and the unit of comparison

Membership of the monetary union gives the comparison a common policy-rate calendar. It still leaves each government with a distinct portfolio of outstanding liabilities and a different schedule for raising funds. Even identical interest rates on new issues would leave different effective rates on the existing stocks. The fiscal consequences of a common change in rates also depend on how much debt has already accumulated. Comparing interest expenditure as a share of GDP without accounting for that stock would therefore combine the price of borrowing with its quantity.

Germany and France also make a useful pair because the ranking of their inflation peaks differs from the ranking of their starting debt ratios. A comparison based on the height of the price shock would direct attention to Germany. One based on the amount of debt exposed to a change in nominal income would direct attention to France. Observing both rankings forces the analysis to specify which outcome a mechanism predicts. Higher consumer inflation, a larger deficit in euros and a larger rise in debt relative to GDP are three separate outcomes.

The principal statistic is the French change in debt as a share of GDP less the German change, measured in percentage points. Subtracting each country's opening ratio removes the pre-existing level difference from the outcome. The opening stock remains an input because it determines how many percentage points of debt are exposed to subsequent growth and interest. This dual role of initial conditions motivates the five-factor exercise. A comparison of terminal levels alone would give substantial weight to the history preceding the energy crisis, while a comparison of changes that ignored the opening stock would discard part of the mechanism operating during it.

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

### 2.1 A bridge from the borrowing requirement to the change in debt

France in 2024 illustrates the distinction between net borrowing and the increase in gross debt. The general-government deficit was €169.118 billion. Gross debt rose from €3,103.248 billion to €3,306.097 billion, a change of €202.849 billion. Subtracting the deficit leaves about €33.731 billion. Dividing this difference by current GDP of €2,935.236 billion gives the 1.15-point adjustment in the decomposition. A reader starting with the deficit alone would understate the increase in the debt stock by nearly one sixth of the recorded increase.

The same bridge works in the other direction in Germany. A deficit of €119.146 billion accompanied a debt increase of €63.555 billion. The resulting adjustment of roughly −€55.591 billion is large enough to change the sign of the annual movement in the ratio. To see why a negative adjustment can occur, consider a government drawing down an existing deposit to meet a payment already included in expenditure. The payment increases net borrowing, while use of the deposit reduces the need to issue new debt. Conversely, borrowing to build a liquid asset position can raise debt without generating an equivalent deficit. These examples establish the accounting possibilities. Identifying the actual mix requires the national adjustment tables.

The distinction also matters for evaluating fiscal consolidation. A government could temporarily restrain the increase in gross debt by using its liquid assets while leaving its primary deficit unchanged. Counting that entire improvement as a recurring saving would overstate the resources available in later budgets. A complete balance-sheet assessment would track the assets used, their liquidity and their return. The gross debt measure used here deliberately keeps the liability stock visible and reports the reconciliation separately.

### 2.2 Matching the price and income measures

A tariff increase on imported gas can raise the consumer price index while reducing household purchasing power. Its effect on current-price domestic production depends on output volumes, intermediate costs and the prices obtained by domestic producers. A consumer basket therefore cannot supply the denominator for the fiscal calculation. Computing nominal growth directly from adjacent annual GDP observations also keeps the numerator and denominator on the same national-accounts vintage. It avoids silently treating a monthly year-on-year inflation rate as a calendar-year growth rate.

The annual flow ratios are calculated from amounts before rounding. Published revenue and expenditure shares have one decimal place, so subtracting them can produce a different last digit from dividing the reported balance by GDP. For Germany in 2024 the two rounded shares imply a deficit of 2.8% of GDP, compared with 2.716% from the amounts. Each rounded share can carry an error of half a tenth, and the errors may run in opposite directions. The observed discrepancy lies inside that combined interval. Using the amount-based series throughout prevents such presentation differences from accumulating in the stock-flow adjustment.

## 3. The inflation and fiscal trajectories

![Monthly HICP inflation and annual gross public debt and fiscal balances for Germany and France from 2019 to 2024. German inflation peaks earlier and higher, and French debt rebounds in 2024.](figures/macroeconomic-trajectories.png)

**Figure 1.** Monthly year-on-year HICP inflation and annual general-government debt and balance. The shaded month marks the start of Russia's full-scale invasion of Ukraine. Inflation had already accelerated by then.

German HICP inflation peaked at 11.6% in October 2022. French inflation reached 7.1% that month, and its sample peak came later, at 7.3% in February 2023. The two peaks therefore differ in timing and magnitude. Both economies moved into disinflation during 2023. [Eurostat, October 2022 HICP release](https://ec.europa.eu/eurostat/documents/2995521/15265521/2-17112022-AP-EN.pdf/) · [Monthly data](results/monthly-hicp.csv)

The pandemic set the starting conditions. Germany's debt ratio increased from 58.35% in 2019 to 67.52% in 2020. France's increased from 98.16% to 114.91%. Both deficits narrowed from 2021 to 2022, then widened in 2023 and 2024. Between 2022 and 2024, Germany's expenditure rose from 48.3% to 49.0% of GDP while revenue slipped from 46.5% to 46.2%. In France, spending fell from 58.4% to 57.0% of GDP and revenue fell further, from 53.7% to 51.2%. That combination widened the French deficit despite a lower expenditure share. [Annual fiscal accounts](results/annual-fiscal.csv)

### 3.1 Duration and the timing of disinflation

A peak gives one observation an unusually prominent role. To examine persistence, count the months in 2022 and 2023 in which annual HICP inflation reached at least 6%. The threshold is a common descriptive yardstick high enough to distinguish the acute phase in both series. It has no role in the debt calculation. Germany crossed it in March 2022 and remained at or above it through August 2023. France entered in June 2022 and left after May 2023. These uninterrupted runs lasted eighteen and twelve months respectively. Raising the threshold to 7% leaves fourteen German months and four French months. [Monthly observations](results/monthly-hicp.csv)

The first half of the German episode was especially intense. From September through November 2022 annual inflation exceeded 10% each month. France's highest readings came in two clusters on either side of December, with October and November at 7.1% and January and February at 7.0% and 7.3%. An annual average smooths over that sequence. The arithmetic average of the twelve published year-on-year rates in 2022 was 8.63% in Germany and 5.90% in France. In 2023 the corresponding averages were 6.11% and 5.68%. The difference compressed from 2.73 points to 0.43. These averages give each monthly rate equal weight and can differ from the growth of an annual average index.

By September 2023 the ranking reversed. Germany recorded 4.3% and France 5.7%. Part of the interpretation lies in the comparison month. The German price level was now measured against September 2022, when annual inflation had jumped to 10.9%. A sharp slowing of a twelve-month rate can coincide with a continuing rise in the level of prices. A household whose income did not recover the earlier loss could therefore still face a higher burden as the annual inflation rate fell. The fiscal analogue is that a slowing rate of spending growth can leave a programme operating at a much higher cash cost than before the shock.

### 3.2 Revenue and expenditure after the peak

The accounts allow a useful diagnostic of the widening deficits. Between 2022 and 2024 Germany's expenditure share rose by 0.7 points and its revenue share fell by 0.3. Both movements worsened the rounded balance. In France the fall in the spending share improved the balance by 1.4 points in isolation, while the revenue decline worsened it by 2.5. Looking only at expenditure restraint would have suggested an improvement in France that disappeared once revenue was included. A fall in a share also allows the underlying euro amount to rise when nominal GDP is growing.

The interest component separates the two cases further. German interest expenditure rose from 0.70% to 1.05% of GDP, accounting for roughly half of the rise in the total expenditure share. French interest rose from 1.92% to 2.05%, so the decline in the French non-interest expenditure share was slightly larger than the fall in total expenditure. Combining these changes with revenue gives a deterioration in the primary balance in both economies. A comparison confined to the headline deficit would mix this movement with the gradual repricing of liabilities inherited from earlier budgets.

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

### 4.2 Timing, accumulation and the interpretation of a swap

The recursion can be expanded to show which observations have time to interact. Define $k_t=(1+i_t)/(1+g_t)$ and let $T$ denote the terminal year. With opening debt $d_0$, the cumulative change is

$$
d_T-d_0 = d_0\left(\prod_{t=1}^T k_t-1\right)
+\sum_{j=1}^T(p_j+a_j)\prod_{t=j+1}^T k_t .
$$

The last product equals one for a flow in the terminal year. A primary deficit in 2022 enters the ratio at its full GDP share that year, then passes through the 2023 and 2024 interest-growth factors. A deficit in 2024 has no such subsequent exposure. When every factor lies below one, an earlier deficit contributes slightly less to the terminal ratio than a later deficit of identical size relative to contemporaneous GDP. Earlier borrowing still incurs interest. The attenuation arises because nominal GDP grows faster than the effective rate on that borrowing.

This expansion resolves a small discrepancy between two valid estimates of the primary deficit contribution. Adding up the annual French contributions and subtracting the German ones gives about 5.83 points. Replacing the primary deficit path in the recursive model gives 5.70 points on average. The annual table assigns subsequent interest and growth to the years in which they occur. The path replacement follows each incremental deficit into the future and shares its interactions with interest and growth across the relevant drivers. The difference of roughly thirteen hundredths of a point is economically interpretable and much larger than an error from rounding the displayed totals.

The treatment of the final year provides a check on the entire method. In a single transition the two flow variables enter additively. Their contributions must equal their observed cross-country differences in every ordering. In 2024 the deficit difference is 2.043876 points and the adjustment difference is 2.416362 points. Each has identical minimum and maximum values in the enumeration. The inherited stock, growth and effective rates still interact, so their ordering ranges remain positive. These different signatures follow directly from the algebra.

### 4.3 Sensitivity to the observation window

The largest change in interpretation comes from removing 2022. In that year German nominal output expanded more rapidly, giving Germany an advantage when the debt exposure is held comparable. Over the next two years French nominal growth was higher. Moving the base to end-2022 removes the first effect and leaves the latter two. The resulting growth contribution ranges from −1.17 to −0.67 points across orders. In the full window it lies between +0.52 and +0.95. Within each window all orders agree on the sign. The reversal is a consequence of the dates chosen.

By contrast, the primary deficit widens the gap in every ordering of all three windows. Its minimum contribution in the full period, 5.68 points, already exceeds the maximum contribution from the stock-flow adjustment, 3.24 points. Focusing solely on 2024 reverses that ordering. A discussion of the three-year divergence should therefore start with operating balances before interest, whereas an investigation of the final year's divergence should first reconcile transactions outside the deficit. The choice of window changes the priority for further empirical work.

A useful robustness exercise removes the adjustments from the annual accounting table while retaining the actual growth and interest contributions. Germany would show a fall of about 3.74 points and France a fall of about 1.18. The remaining gap is approximately 2.56 points. This calculation isolates the contribution printed in the annual accounts. A forward simulation that set every adjustment to zero would also change the stocks on which later interest and growth operate. The two procedures answer different questions, which is why the table sum and the recursive swap have been kept separate.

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

### 5.2 Repricing the debt stock over three budgets

The one-year stabilisation exercise takes the interest bill inherited from 2024 as given. A treasury preparing several budgets also needs to know how rapidly a change in financing conditions reaches the average cost of debt. Suppose that the rate toward which the stock converges rises by one percentage point relative to each country's initial effective rate. In each subsequent year a fraction $\lambda$ of the remaining difference passes into the effective rate. For horizon $t$ the assumed rate is

$$
i_t=i_0+0.01\,[1-(1-\lambda)^t].
$$

At half transmission the effective rate rises by 50, 75 and 87.5 basis points relative to its initial value in successive years. These increments describe the level relative to the starting point. Adding them together would count the first repricing several times. The exercise compares three speeds with unchanged rates at each of the earlier nominal growth assumptions. Each country starts from its own end-2024 debt ratio and retains its 2024 primary balance. All future stock-flow adjustments are set to zero. The resulting twenty-four paths yield [seventy-two annual observations](results/repricing.csv).

This formulation isolates an exposure that a single interest shock cannot describe. Two governments facing identical eventual funding costs can have different interim budgets if they refinance at different speeds. The parameter absorbs the effects of timing in a reduced form. Estimating it for a particular issuer would require a maturity schedule, the share of floating and indexed obligations, the treatment of new borrowing and assumptions about the yield curve. Using common speeds here allows the size of the outstanding stock to drive the comparison. Assigning different speeds without those data would build an additional national difference into the result.

| Nominal growth 3%, change over three periods | German debt, pp | French debt, pp | German annual adjustment, pp of GDP | French annual adjustment, pp of GDP |
|---|---:|---:|---:|---:|
| Effective rates unchanged | 2.73 | 7.58 | 0.92 | 2.55 |
| One quarter of remaining gap each year | 3.49 | 8.99 | 1.17 | 3.01 |
| Half each year | 4.02 | 9.96 | 1.34 | 3.33 |
| Full transmission immediately | 4.54 | 10.93 | 1.52 | 3.64 |

In the half-transmission case, the German debt ratio progresses from 61.42% to 62.64%, 64.00% and 65.43%. The French sequence begins at 112.63% and reaches 115.73%, 119.10% and 122.59%. The extra increase relative to unchanged effective rates is 1.29 points for Germany and 2.38 for France. Dividing the second increment by the first gives about 1.85, close to the ratio of their opening debts. This is a useful approximation for comparing exposure. The exact multiple also reflects the differences in deficits and the interest charged on debt accumulated during the exercise.

### 5.3 A constant annual adjustment and a terminal target

The last two columns express the improvement in the primary balance, relative to 2024, that would restore the opening debt ratio at the end of three years. Let $d_t^0$ be the unadjusted path and let $L_t$ measure the reduction in debt produced by a one-point increase in the primary surplus in each period beginning with the first. Because the recursion is linear in the fiscal flows, the effect of a common annual improvement $x$ is exactly $xL_t$. Starting with $L_0=0$ gives

$$
L_t=1+k_tL_{t-1},\qquad x=\frac{d_T^0-d_0}{L_T}.
$$

The unit term is the current budget improvement. The other term carries previous improvements forward at the interest-growth factor. With a constant factor and zero adjustments outside the deficit, the same primary balance that stabilises the first year also stabilises every later year. This provides a direct check against the one-period model. With changing rates, the constant annual balance that hits the terminal target can allow temporary deviations on the way. The [independent test](test_repricing.py) substitutes the solved balance into each period and checks the resulting stock at all three horizons.

For Germany under half transmission, improving the balance by 1.34 points every year means replacing a primary deficit of 1.67% of GDP with one of about 0.33%. It means holding that improved balance for three years. Increasing the adjustment by another 1.34 points in each successive budget would produce a very different path. For France a 3.33-point annual improvement leaves a primary deficit of about 0.39%. The gap between the two required deficit levels is small compared with the difference in the effort needed to reach them. The initial fiscal position explains much of the distance between the adjustment columns.

Delaying the entire response until the last year changes its scale. Since one unit of terminal-year improvement enters the final ratio one for one, the required last-year improvement would be 4.02 points in Germany and 9.96 points in France under half transmission. Those figures measure the concentration of adjustment in one budget. They cannot rank the welfare cost of alternative schedules. A spending reduction or tax increase may itself change output, and the economic cost of tightening can depend on the state of demand. The fixed-growth paths give the accounting comparison that a model with fiscal multipliers would need to modify.

### 5.4 Growth sensitivity and the sign of the interest differential

The 5% growth case shows why a favourable interest-growth differential can coexist with a rising debt ratio. With half transmission the German effective rate reaches 2.62% by the third period, still well below the growth assumption. Nevertheless the cumulative debt change is positive at 0.53 points. France reaches an effective rate of 2.81% and a cumulative increase of 3.50 points. In both cases the relief on inherited liabilities is smaller over the horizon than the additional borrowing generated by the primary deficits. In Germany the sign even differs from that of the one-year unchanged-rate calculation at the same growth rate.

The discussion of safe rates and growth in [Blanchard (2019)](https://doi.org/10.1257/aer.109.4.1197) helps distinguish two issues. A government may face a low cost of carrying an existing stock while still making fiscal decisions that add substantial new borrowing. This exercise uses an average accounting rate on the inherited stock. A market assessment of fiscal risk would also have to examine marginal funding rates and the possibility that weak growth and high borrowing costs occur together. The stress table holds growth fixed within a row, allowing the direct arithmetic of transmission to be read separately.

For budget monitoring, the most useful comparison is the shift from the first row to a specified transmission speed. At 3% growth, moving from unchanged rates to half transmission raises the annual adjustment by about 0.42 points in Germany and 0.77 in France. A budget authority could update those two figures as new information on refinancing becomes available while keeping the baseline primary balance visible. Reporting only the final debt ratios would make it difficult to distinguish revisions due to financing conditions from a revision of discretionary policy. [Scenario implementation](repricing.py)

## 6. Policy choices and fiscal implications

**Energy relief.** Germany's gas and electricity price brakes applied reference prices of €0.12 and €0.40 per kWh to a basic consumption quota for eligible smaller users. France intervened directly in regulated energy prices. A Banque de France simulation estimates that France's tariff-shield measures lowered cumulative HICP inflation by 2.2 percentage points over 2022–2023 relative to its modelled counterfactual. For future relief, compare the distribution of transfers, marginal incentives to conserve energy, and total cost including compensation to suppliers. Britain's £400 Energy Bills Support Scheme reached eligible domestic electricity customers broadly, alongside separate means-tested support. Its programme design illustrates how broad bill credits and targeted transfers can coexist. [German Stability Programme 2023](https://www.bundesfinanzministerium.de/Content/EN/Downloads/Public-Finances/Stability-Programmes/german-stability-programme-2023.pdf?__blob=publicationFile&v=2#page=27) · [Banque de France, Bulletin 253/4](https://www.banque-france.fr/system/files/2024-07/824023_BDF253_4_EN_tariff_shield_Vfinale.pdf) · [UK Government, cost-of-living support](https://www.gov.uk/government/publications/cost-of-living-support/cost-of-living-support-factsheet-26-may-2022)

**Refinancing and fiscal oversight.** ECB tightening raised the common deposit facility rate from −0.50% before July 2022 to 4.00% in September 2023. Pass-through to the interest bill depends on debt maturity, indexation and refinancing schedules. Germany's federal audit office reviewed the effects of special funds for defence and crisis support on budget transparency. Consolidated reporting of commitments, actual disbursements and remaining financing needs would make their implications easier to track. For France, multi-year spending reviews and explicit primary-balance targets would make the growth sensitivity visible in annual budgeting. [ECB policy-rate history](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.pl.html) · [Bundesrechnungshof special-funds report](https://bundesrechnungshof.de/berichte/sondervermoegen-des-bundes-und-die-damit-verbundenen-auswirkungen-auf-die-haushaltstransparenz-sowie-die-funktionsfaehigkeit-der-schuldenregel)

**Protection and labour participation.** Germany accounted for 27.8% of EU temporary-protection beneficiaries fleeing Ukraine at end-March 2025. The fiscal implications of reception and integration depend on household needs, participation, taxable earnings and benefit eligibility. Childcare, language instruction and recognition of qualifications are measurable policy levers. Their effects should be evaluated through cohort-level employment, earnings and programme-cost data. [Eurostat temporary-protection release](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250512-1) · [Brücker et al., Ukrainian Refugees in Germany](https://www.diw-berlin.de/de/diw_01.c.983602.de/publikationen/externe_monographien/2022/ukrainian_refugees_in_germany__escape__arrival_and_everyday_life.html)

### 6.1 A programme-level reconciliation for energy relief

A useful next step for evaluating a price intervention is to construct a ledger that follows a claim from the household meter through to the government balance sheet. For each eligible group the first entries would be the reference quantity, the contractual tariff, the supported tariff and the dates to which the discount applies. Multiplying the eligible quantity by the covered price difference gives a gross entitlement. Aggregating this amount across groups provides a benchmark against which actual payment claims can be reconciled. A cap on eligible quantities or a contract already priced below the threshold can materially reduce that sum.

The second stage would record when the supplier recognised a claim, when the public authority accepted it and when cash changed hands. A delay between those dates could shift cash financing into a different year from the recorded expense. Recoveries, taxes and repayments would have their own entries. In particular, a headline spending envelope gives an upper authorisation for a programme. Treating it as an observed payment would assign the entire envelope to the deficit even when market prices had already fallen below the compensation threshold.

The final stage would match fiscal cost to household benefit. One useful statistic is the reduction in expenditure on a fixed energy basket per euro of net public cost. A second is the reduction as a share of disposable income by income group. The first is sensitive to delivery costs and the treatment of suppliers. The second reflects differences in income and consumption needs. Measuring the change in physical consumption separately would help identify whether a lower bill resulted from a lower supported price or from consuming less energy. Together these records would permit a direct comparison of instruments that generate similar aggregate inflation paths but distribute the fiscal burden differently.

This design also gives a practical test of the aggregate interpretation. Sum the verified programme expenses by accounting year, reconcile cash timing separately and compare the change in net expenses with the change in the primary balance. The unexplained remainder then belongs to a clearly defined set of other revenues and expenditures. Assigning that remainder to the energy crisis would require further evidence about the behaviour of those items.

## 7. Fiscal adjustment across horizons

The two countries diverged most sharply when nominal growth was already slowing. In 2024 the difference between the two stock-flow adjustments alone exceeded the difference between their primary deficits. Across the entire three-year episode the ranking reverses. Persistent borrowing before interest explains the largest positive contribution to the gap, while France’s high initial debt temporarily reduced it. The direction of the opening-stock effect follows from the interest-growth differential and can reverse if that differential changes sign.

The same exposure reappears in the medium-term calculations. A larger stock magnifies the benefit of rapid nominal growth and increases the budget cost of gradual repricing. At 3% nominal growth, passing half the remaining one-point rate shock into effective costs each year adds about 2.38 points to France’s three-year debt movement and 1.29 to Germany’s. A fiscal assessment that joins the annual accounts to a refinancing schedule can therefore distinguish a temporary improvement in the ratio from a lasting reduction in the borrowing requirement.
