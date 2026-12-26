On 28 September 2026 the yield on 10-year bonds of the euro area's safest governments reached 3.6%, the highest since April 2011. At the end of 2021 it was below zero. This dataset has euro area government bond yields from 3 months to 30 years, for every business day since September 2004, as estimated by the European Central Bank.

## What stands out

- **Free money ended in March 2022.** The 10-year yield for AAA-rated governments was below zero on 779 days between June 2016 and March 2022. It has been above zero every day since.
- **For a while even 30-year loans paid less than nothing.** The 30-year yield closed below zero on 206 days between August 2019 and December 2021. It was 3.7% on 23 December 2026.
- **The debt crisis shows up as a gap.** In July 2012 governments as a whole paid 1.9 percentage points more than the AAA-rated ones to borrow for 10 years. Before 2008 the gap was under 0.1. In December 2026 it was 0.6.
- **Yields are still below their 2008 peak.** The AAA 10-year yield was 4.8% in June 2008.

## Data

- `data/yields.csv`: two rows per business day, one for governments rated AAA and one for all euro area governments, with a column for each of ten maturities.

A bond's yield is what a buyer earns a year by paying today's price and holding the bond until it is repaid.

## Caveats

- **The AAA group changes.** The rating agency Fitch decides who is in it, and it has fewer members than in 2008. Part of any change in the gap comes from governments leaving it.
- **"All governments" includes the AAA ones**, so the gap is smaller than the gap between, say, Italy and Germany. For single countries see [long-term interest rates](https://datahub.io/core/long-term-interest-rates).
- **These are fitted curves, not the price of any one bond.** The ECB draws a smooth curve through the bonds that trade that day. Its figures are spot rates, for a bond repaid in one payment, so they differ a little from the yields quoted in the news.
- **They are market yields, not what governments pay on all their debt.** Most of it was borrowed earlier, at other rates.
- **Yields don't take account of inflation.**

## Source and licence

Source: ECB statistics, [Euro area yield curves](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/html/index.en.html), retrieved 26 December 2026. The [ECB's policy](https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html) lets anyone reuse its statistics free of charge, commercially too, if the source is quoted and the figures are not modified. We chose ten maturities and put them in columns; every figure is as published. Our compilation is CC BY 4.0.

## Upkeep

Updated daily, Monday to Friday: a job fetches the ECB's figures and checks them before publishing. The ECB posts each business day at noon on the next one. Figures quoted here and in the chart text are as of 23 December 2026.
