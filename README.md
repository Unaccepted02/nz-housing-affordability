# New Zealand rental affordability

[Download the Power BI report](powerbi/NZ%20Rental%20Affordability.pbix) · [Desktop checks and expected results](powerbi/QA.md)

Compare annualised median weekly rent with median annual household income. The benchmark covers New Zealand nationally at the 2013, 2018 and 2023 censuses and compares Auckland and Wellington regional council areas in 2023. The policy brief explains the findings and limitations.

## Reproduce

Python 3.11+ with SQLite 3.37+ and base R 4.4 are sufficient. Run commands from the repository root.

1. Create two local JSON files named `rent.json` and `income.json` in a directory outside this repository. Each is an array of objects with `geo`, `year` and `nzd` keys. Use the source releases and values below.
2. Run `python build.py /path/to/local-input /path/to/results`.
3. Run `Rscript analyse.R /path/to/results`. On Windows use the full Rscript path if needed.

| Geography key | Census year | Weekly rent NZD | Annual household income NZD |
|---|---:|---:|---:|
| NZ | 2013 | 280 | 63800 |
| NZ | 2018 | 340 | 75700 |
| NZ | 2023 | 450 | 97000 |
| Auckland | 2023 | 540 | 116800 |
| Wellington | 2023 | 500 | 114500 |

Sources are Stats NZ's [census housing release](https://www.stats.govt.nz/information-releases/2023-census-population-dwelling-and-housing-highlights/) and [census household release](https://www.stats.govt.nz/information-releases/2023-census-household-family-and-extended-family-highlights/). Stats NZ content is generally available under [CC BY 4.0](https://www.stats.govt.nz/copyright/). Attribute Stats NZ and identify derived calculations separately.

## Indicators

| Field | Definition |
|---|---|
| geo | Stable geography key shared by both input series |
| year | Census year for both inputs |
| weekly_rent_nzd | Median weekly rent for renting households, nominal NZD |
| annual_income_nzd | Median annual total household income, nominal NZD |
| rent_income_ratio | Weekly rent × 52 ÷ annual household income |
| change_pp | Difference from the prior available census, in percentage points |

The denominator covers households across tenures. The ratio compares two published medians and cannot estimate the share of renter households experiencing housing stress. Both series are indexed by census year. Income has a 12-month reference period and rent describes rents around the census. Match regional boundaries before adding region-year records. Never aggregate regional medians to construct national medians.

The SQL model enforces unique keys and positive values. The build rejects unmatched geography-years. R calculates within-geography changes and independently checks the ratio.

Open the [native Power BI project](powerbi/NZ%20Rental%20Affordability.pbip) in Desktop or follow the [report guide](powerbi/README.md). See the [policy brief](POLICY-BRIEF.md), [Power BI setup](powerbi/README.md) and [dashboard preview](results/preview.svg).
