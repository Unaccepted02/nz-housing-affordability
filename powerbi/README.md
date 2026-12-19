# Power BI report setup

Create a text parameter named `CsvPath` with the absolute path to `results/affordability.csv`. Create a blank query named `Affordability` and paste the M code from `Affordability.pq` into Advanced Editor. Apply the query and add the measure in `measures.dax` with Percentage formatting.

For the national line chart, use year on the horizontal axis, the measure on the vertical axis and filter geo to NZ. For the 2023 comparison, use geo on the vertical axis, the measure on the horizontal axis and filter year to 2023. Sort by the measure. Show the NZ benchmark alongside the two regions. Add weekly rent and annual income as tooltips with **Don't summarize** selected.

The measure returns blank when the filter context covers multiple observations. See the [static report preview](../results/preview.svg).
