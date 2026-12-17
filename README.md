# Retail Pricing & Multi-Source Data Integration

**Reese (Reezy) Hudson** | Python · pandas · SQLite · SQL · ETL

A portfolio redevelopment of an undergraduate DATA 202 lab at the University of Tennessee, Knoxville. This project integrates CSV, newline-delimited JSON, Excel, and SQLite inputs, reconciles secondary records against a reference database, and analyzes historical avocado prices.

## Results

- 18,249 primary records across 54 region labels, January 2015–March 2018.
- All 20 secondary records reconciled against the SQLite reference.
- 12 secondary keys overlap the primary dataset; the datasets remain separate to prevent double counting.
- Mean recorded conventional price: USD 1.16; organic: USD 1.65 (42.83% premium).

## Architecture

```mermaid
flowchart TD
 A[Primary CSV] --> B[Normalize and validate]
 C[NY JSON] --> D[Normalize and concatenate]
 E[SF Excel] --> D
 F[SQLite reference] --> G[Key and numeric reconciliation]
 D --> G
 B --> H[SQLite primary_prices]
 G --> I[SQLite secondary_prices]
 H --> J[SQL and charts]
 G --> K[Quality report]
```

## Run locally

Use Python 3.10 or later. Place the four original files in `data/` as described in [data instructions](data/README.md).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python pipeline.py
python analysis.py
python -m pytest -q
```

The pipeline creates `output/retail.db`, `output/reconciliation.csv`, and `output/quality.json`. The analysis script generates charts. SQL examples are in `sql/analytical_queries.sql`.

## Visual findings

![Monthly prices](visualizations/monthly_prices.png)
![Product types](visualizations/product_types.png)
![Regional prices](visualizations/regional_prices.png)
![Seasonality](visualizations/seasonality.png)

## Documentation

See [methodology](docs/methodology.md), [data dictionary](docs/data_dictionary.md), and [database design](docs/architecture.md). The notebook provides an interactive walkthrough of the pipeline.

## Limitations and attribution

Prices are unweighted means of reported observations, not transaction-weighted prices. Region labels include aggregate markets, so volumes should not be summed across all regions. Seasonal patterns are descriptive and the final year is incomplete. The secondary records are course-provided and not assumed to be equivalent to the primary series. Raw data is excluded pending redistribution permission. Original academic lab objectives were provided by the course instructor; this repository contains a refactored portfolio implementation.
