# Interview walkthrough

## 60–90 second introduction

I wanted to know whether rents rose faster than household incomes in New Zealand, and what a housing analyst could do with that information.

I matched Stats NZ rent and income medians by census year and geography, used SQLite to catch duplicate and unmatched records, and used R to check the ratio and measure changes. In Power BI, you can filter by year or region and click a bar to see the source figures. The report refreshes from an embedded snapshot.

The national benchmark rose from about 23.4 percent in 2018 to 24.1 percent in 2023. Auckland had the highest rent among the places in the report, but its higher household income median put its ratio close to the national figure.

The biggest decision was how to describe that result. The income figure includes homeowners, while the rent figure comes from renters. I'd use the dashboard to choose what to investigate, then look at rent and disposable income for the same renter households before recommending where to target support.

## Technical follow-ups

**Why use a ratio of medians?**

The published releases provide comparable headline medians. Their ratio is easy to reproduce across census years and gives a starting point for comparing rent and income. A distribution of individual rent burdens requires paired rent and income observations for renter households.

**How did you prevent a bad join?**

Both input tables use geography and census year as a composite primary key. The build checks for missing keys in both directions before exporting the join. Rent and income values must be positive. An extra row or a duplicate stops the build before it can produce a misleading comparison.

**Why use both SQL and R?**

SQLite handles the data contract and the join. R checks the ratio from the exported inputs and computes percentage-point changes within each geography. For example, the 2018 to 2023 national change is about 0.77 percentage points from the unrounded ratios.

**How does Power BI handle totals and filtering?**

The three measures display values when the filter context contains one geography-year record. The ratio uses the two guarded measures, so a total over several regions or census years is blank. Both slicers filter the charts and observation table, and a chart selection cross-filters the other chart and the table.

**How would you extend it?**

I would first confirm that new figures use matching boundaries, populations and reference periods. I would add the normalized inputs, run the SQL and R validation, regenerate the snapshot and repeat the Desktop QA checks. I would keep new-tenancy rent data in a separately labelled series and use the published national median for national comparisons.

**How would you demonstrate it in a live interview?**

Choose 2023 and point out the national, Auckland and Wellington bars. Select Wellington and read the underlying NZ$500 weekly rent and NZ$114,500 annual household income. Clear the selections, select New Zealand and show the three census years. Finish by explaining the renter-only analysis you would commission next.

[Power BI QA and acceptance evidence](../powerbi/QA.md) · [Business recommendations](business-recommendations.md)
