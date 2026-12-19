# Desktop acceptance checklist

## Desktop verification on 20 December 2026

Power BI Desktop 2.161.851.0 · source `8dcd6ba` · refreshed embedded snapshot

All five observations loaded. Selecting the Auckland bar filtered the trend and table to one point in 2023 (NZ$540 weekly rent, NZ$116,800 annual income, 24.0%). Clearing the selection restored all five rows.

Saved as [NZ Rental Affordability.pbix](NZ%20Rental%20Affordability.pbix) after clearing selections. The standalone PBIX reopened in Desktop with the default data visible before any manual refresh. The archive passed its integrity check and contains a data model and 7 visual definitions.

SHA-256: `7af17678c250c9b19e321101132ab0fbc1704fee62cd7c2d7e56be7a9d7a20a5`

The remaining steps below are repeatable acceptance criteria. Only the observations above are recorded as tested.

## Expected observations

| Geography | Census year | Weekly rent (NZ$) | Annual household income (NZ$) | Rent to income ratio |
|---|---:|---:|---:|---:|
| New Zealand | 2013 | 280 | 63,800 | 22.8% |
| New Zealand | 2018 | 340 | 75,700 | 23.4% |
| New Zealand | 2023 | 450 | 97,000 | 24.1% |
| Auckland | 2023 | 540 | 116,800 | 24.0% |
| Wellington | 2023 | 500 | 114,500 | 22.7% |

The ratio is 52 × weekly rent ÷ annual household income. The model formats it to one decimal place. The two component medians come from separate populations. Each measure returns blank when its filter context contains several observations.

## Refresh and interactions

| Step | Desktop action | Expected result |
|---|---|---|
| 1 | Open `NZ Rental Affordability.pbip` from a fresh copy of the project. Select **Home → Refresh**, then clear slicers and chart selections. | Refresh needs no external path or credentials. The detail table shows all five rows. The NZ trend has three points. Auckland and Wellington each have a 2023 point. |
| 2 | Set **Census year** to **2023**, leaving Geography clear. | Exactly three detail rows and three comparison bars. New Zealand 24.1%, Auckland 24.0%, Wellington 22.7%. |
| 3 | With 2023 still selected, click the Wellington bar. | The trend and detail table filter to Wellington 2023. The detail row shows NZ$500, NZ$114,500 and 22.7%. Click the selected bar again or click an empty area of its visual to clear it. |
| 4 | Clear Census year. Set **Geography** to **New Zealand**. | The trend shows 2013, 2018 and 2023 in chronological order, with 22.8%, 23.4% and 24.1%. The comparison chart and detail table each contain three national observations. |
| 5 | With New Zealand still selected, click the 2018 trend point. | The comparison and detail table filter to New Zealand 2018, showing 23.4%, NZ$340 weekly rent and NZ$75,700 annual income. |
| 6 | Clear all selections. Set **Geography** to **Auckland**. | One detail row, at 24.0% in 2023. The trend displays a single marker. If the year slicer allows a 2018 selection under this filter, the visuals should show no observation for that combination. |
| 7 | Clear the two slicers and any chart selection. Inspect totals, if visible. | The five detail rows return. There is no grand-total rent, income or ratio. |

## Visual review on the report canvas

- At **Fit to page**, check that the report title, slicer headings, legends, axis labels, and source and method text fit without clipping. At **Actual size**, check that Wellington and New Zealand fit on the comparison axis and that the table values are visible without horizontal scrolling.
- Check that the percentage format is consistent across tooltips, comparison labels and the detail table. Prefer a zero baseline for the comparison bars and a readable year legend that distinguishes 2013, 2018 and 2023 without relying on colour alone.
- Check the trend markers at **2023**. Both regional series have only one point, and Auckland and New Zealand are about 0.08 percentage points apart. If markers overlap, use the comparison bars and detail table for exact values and keep the trend markers discoverable via the legend and tooltips.
- Keep geography and year slicers aligned. If the detail visual clips any of its five rows at default zoom, increase its height or tighten row padding before reducing text size. Keep the coverage and source note visible.

## PBIX export acceptance

Clear all selections before saving. From Desktop, save a copy as a Power BI Desktop file (`.pbix`). Reopen that file, refresh it, and repeat steps 2, 3 and 5. Record the export path and observed results. The reopened copy should retain the report layout, five embedded observations and filter interactions.
