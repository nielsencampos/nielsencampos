---
topic: Data Quality
logo: logos/shield-check.svg
links:
  - {title: "Data quality (Wikipedia)", url: "https://en.wikipedia.org/wiki/Data_quality"}
---
Data quality describes how well data fits its intended use, usually measured along dimensions such as accuracy, completeness, consistency, timeliness, validity and uniqueness. Poor data quality shows up as missing values, duplicates, broken references, stale tables or numbers that disagree between reports, and it erodes trust in analytics, breaks downstream systems and leads to wrong decisions. Because data passes through many systems before it is consumed, quality problems are cheapest to fix when they are detected close to where they are introduced.

In data pipelines, quality is enforced with automated checks: schema and type validation at ingestion, constraints such as not-null, uniqueness and referential integrity, range and distribution tests, row-count reconciliation against sources, and freshness monitoring. Tools such as dbt tests, Great Expectations and Soda codify these rules, while data observability platforms track anomalies over time. Data contracts between producers and consumers move responsibility upstream. A key design choice is whether a failed check blocks the pipeline, quarantines bad records or only raises an alert, which trades correctness against availability.
