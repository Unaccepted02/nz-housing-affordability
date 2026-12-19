# Power BI Desktop report

Open [NZ Rental Affordability.pbip](NZ%20Rental%20Affordability.pbip) in a recent Power BI Desktop release with Power BI Project and enhanced report format (PBIR) support. Enable the corresponding preview options and restart Desktop if your release requires it. Keep the Report and SemanticModel directories beside the entry point. Use **Home → Refresh** on first open if the visuals have yet to load. The import model embeds five published Stats NZ geography-year aggregates in a Power Query table and refreshes without a file path, network connection or credentials.

Choose **Geography** and **Census year** to filter the trend, comparison and underlying observations. Select a chart point or bar to cross-filter the other chart and the observation table. Clear selections to restore all five rows. Earlier regional combinations are absent because the data covers Auckland and Wellington in 2023 only. The DAX measures return blank unless exactly one geography-year row is in context, so published medians cannot be summed across geography or time.

## Update the embedded data

Regenerate the public aggregates with the commands in the [repository guide](../README.md). From the repository root, run:

```sh
python powerbi/sync_snapshot.py
python powerbi/sync_snapshot.py --check
```

Close Desktop before updating project files, then reopen and refresh. To validate PBIP and PBIR JSON against Microsoft's published schemas, install `jsonschema` and run `python powerbi/sync_snapshot.py --check --schemas` with network access. The script also checks the ratio arithmetic, geography-year uniqueness, snapshot contents and visual field bindings.

## Desktop acceptance checks

1. Refresh with the repository in any local folder. The observation table should show five rows.
2. Select 2023. The comparison should show New Zealand at 24.1%, Auckland at 24.0% and Wellington at 22.7%.
3. Select Wellington's bar. The observation table should show one row with NZ$500 weekly rent and NZ$114,500 annual household income.
4. Clear both slicers and chart selections. The national trend should show three observations and the table should restore all five.

## Import the CSV separately

Create a text parameter named `CsvPath` with the absolute path to `results/affordability.csv`. Create a blank query named `Affordability` and paste the M code from `Affordability.pq` into Advanced Editor. Apply the query and add the measure in `measures.dax` with Percentage formatting.

For the national line chart, use year on the horizontal axis, the measure on the vertical axis and filter geo to NZ. For the 2023 comparison, use geo on the vertical axis, the measure on the horizontal axis and filter year to 2023. Sort by the measure. Show the NZ benchmark alongside the two regions. Add weekly rent and annual income as tooltips with **Don't summarize** selected.

The measure returns blank when the filter context covers multiple observations. See the [static report preview](../results/preview.svg).
