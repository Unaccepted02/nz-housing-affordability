# Contributing to New Zealand housing

## Trace a change

Start with a question in an issue. Reference its number in the commit or pull request. Prefer one analytical change per commit. When changing a metric, update its definition, SQL, tests and report together.

For a data refresh, record the source URL, retrieval date, release identifier or checksum, coverage and reuse terms. Keep credentials, unlicensed extracts and caches local. Preserve a small synthetic regression case when fixing a bug.

## Review checklist

These are review targets. Mark untested cases explicitly in the pull request.

- Document the geographic boundary vintage, reporting period and population behind each series. Count unmatched area-period keys before filtering.
- Verify how weekly and annual units are aligned. Document gross or disposable income and the reference household.
- Test suppression, missing observations and a zero denominator. Never coerce a suppressed value to zero.
- Distinguish a ratio of regional aggregates from household-level hardship. Note any breaks in the series.

## Release evidence

Reproduce the documented workflow from a clean checkout. Record commands, versions, row counts and failed checks. Reconcile one dashboard value with a direct calculation using the same filters. Label fixture outputs in the preview itself.

Tag a reviewed version with a short release note listing the data vintage, metric changes, limitations and any migration steps. For a breaking definition change, retain the old release for comparison.
