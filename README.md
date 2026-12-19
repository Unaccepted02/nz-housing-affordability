# New Zealand rental affordability

A reproducible census benchmark for housing analysts. Compare what renting households paid with what households across all tenures earned, using Stats NZ data for New Zealand in 2013, 2018 and 2023 and for Auckland and Wellington in 2023.

[Download the Power BI report (.pbix)](powerbi/NZ%20Rental%20Affordability.pbix) · [Open the editable project (.pbip)](powerbi/NZ%20Rental%20Affordability.pbip) · [Desktop QA and acceptance evidence](powerbi/QA.md)

![Power BI rental affordability report with the national trend, a 2023 comparison and all five census observations](docs/powerbi-rentals.png)

*Power BI Desktop · Rental affordability.* Select the **Auckland** bar in the report to see how NZ$540 in median weekly rent and NZ$116,800 in median annual household income produce a 24.0% benchmark. Clear the selection to restore all five observations.

## Findings

- **The national benchmark rose from 22.8% in 2013 to 24.1% in 2023.** Between 2018 and 2023, median weekly rent rose 32.4% and median annual household income rose 28.1%. The benchmark increased by 0.77 percentage points.
- **Auckland and Wellington both had higher median rents than the national figure in 2023.** Auckland's benchmark was 24.0% at NZ$540 per week, and Wellington's was 22.7% at NZ$500. Their higher household income medians help explain why their ratios were similar to or below the national 24.1%.

Use the benchmark to decide where to investigate renter affordability. To target support, measure rent and disposable income for the same renter households and examine how burden varies by income group. [Policy brief](POLICY-BRIEF.md) · [Business recommendations](docs/business-recommendations.md) · [Interview walkthrough](docs/interview-guide.md)

## Explore the report

Open the PBIX in Power BI Desktop. Select a census year or geography, then click a point or bar to cross-filter the comparison and detail views. Clear selections to restore all five observations. The model embeds the published aggregates and can refresh without a file path or credentials. The editable PBIP and its companion folders are also available. [Report guide](powerbi/README.md) · [Static preview](results/preview.svg)

## Reproduce the analysis

Use Python 3.11+ with SQLite 3.37+ and base R 4.4. From the repository root, build the results from local inputs.

1. Create `rent.json` and `income.json` in a local directory outside the repository. Each file contains a JSON array of records with `geo`, `year` and `nzd`. Use the values below, with weekly rent in the rent file and annual household income in the income file.
2. Run the commands below, replacing `local-input` with your local input directory. On Windows, use the full `Rscript.exe` path if it is outside your PATH.

```sh
python build.py /path/to/local-input results
Rscript analyse.R results
python -B -m unittest discover -s tests
python powerbi/sync_snapshot.py --check
```

SQLite enforces unique geography-year keys and positive values. The Python build rejects unmatched keys and exports [CSV](results/affordability.csv) and [JSON](results/affordability.json). R independently checks the ratio, computes [changes in percentage points](results/changes.csv) and draws the static preview. Tests use synthetic records. The report and results use published aggregates. Rebuild the embedded Power BI snapshot after source updates. [Snapshot update instructions](powerbi/README.md#update-the-embedded-data)

| Geography key | Census year | Weekly rent (NZ$) | Annual household income (NZ$) |
|---|---:|---:|---:|
| NZ | 2013 | 280 | 63,800 |
| NZ | 2018 | 340 | 75,700 |
| NZ | 2023 | 450 | 97,000 |
| Auckland | 2023 | 540 | 116,800 |
| Wellington | 2023 | 500 | 114,500 |

## Sources and indicator definitions

The inputs are published Stats NZ census medians. Stats NZ content is generally available under CC BY 4.0. Attribute Stats NZ and identify the derived calculations when reusing these results. [Census housing release](https://www.stats.govt.nz/information-releases/2023-census-population-dwelling-and-housing-highlights/) · [Census household release](https://www.stats.govt.nz/information-releases/2023-census-household-family-and-extended-family-highlights/) · [Stats NZ copyright](https://www.stats.govt.nz/copyright/)

| Field | Definition |
|---|---|
| `geo` | Geography key shared by both inputs. `NZ` uses the published national medians. |
| `year` | Census year shared by both inputs |
| `weekly_rent_nzd` | Median weekly rent for renting households, nominal NZD |
| `annual_income_nzd` | Median annual total household income across tenures, nominal NZD |
| `rent_income_ratio` | Median weekly rent × 52 ÷ median annual household income |
| `change_pp` | Change from the prior available observation in the same geography, in percentage points |
| `prior_year` | Census year used for the preceding comparison |

Rent describes rents around the census. Income covers the 12 months ending 31 March of the census year. The ratio compares two published medians from different populations. It cannot estimate actual renter burden, causal effects or current market conditions. Regional coverage is limited to Auckland and Wellington in 2023. To extend coverage, match census years and boundaries, preserve missing observations, and use the separately published national value.

## Rebuild the web preview

The [web dashboard](docs/dashboard.html) and its [static preview](docs/dashboard.png) use the same published aggregates. The report images above come directly from Power BI Desktop via PDF export.

Run `python docs/build_dashboard.py` from the repository root with Python 3.10 or later. The script reads the published CSV files and writes a self-contained HTML dashboard. Open `docs/dashboard.html` locally at 1280 × 700 and capture the viewport as `docs/dashboard.png` after updating the data. Review the date range and annotations when extending the snapshot.
