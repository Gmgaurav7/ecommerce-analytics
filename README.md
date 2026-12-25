# E-commerce Analytics — Olist Brazilian Marketplace

![Python](https://img.shields.io/badge/Python-pandas-blue) ![SQL](https://img.shields.io/badge/SQL-PostgreSQL-blue) ![Dashboard](https://img.shields.io/badge/Dashboard-Streamlit%20%7C%20HTML%20%7C%20Power%20BI-teal) ![Pipeline](https://img.shields.io/badge/Pipeline-GitHub%20Actions-green) ![Data](https://img.shields.io/badge/Data-Olist%20CC%20BY--NC--SA%204.0-orange)

End-to-end Business Analyst project on ~100k real anonymised Olist orders (2016–2018): SQL + Python analysis, BA report suite, presentation, interactive dashboards and an automated bronze→silver→gold data pipeline.

## Table of contents
- [Key findings](#key-findings) · [Architecture](#architecture) · [Repository structure](#repository-structure)
- [How to reproduce](#how-to-reproduce) · [Dashboards](#dashboards) · [Pipeline](#pipeline)
- [BA deliverables](#ba-deliverables) · [Limitations](#limitations) · [Licence & attribution](#licence--attribution)

## Key findings
- 99,441 orders; 96,478 delivered; item revenue **R$13,221,498.11**, freight R$2.20M (14.26% of GMV), AOV **R$137.04** (median R$86.57).
- Repeat customers only **3.00%** (5.51% of revenue) — acquisition-heavy marketplace; retention is the opportunity.
- Avg delivery 12.56 days, **8.11% late**; late orders review **2.57 vs 4.29** on-time — delivery reliability drives satisfaction.
- Top categories: health_beauty, watches_gifts, bed_bath_table (`unknown` category = R$175,967, kept so category revenue reconciles to total).
- Cancel rate 0.63%. Top-10 sellers = 13.27% of revenue (fragmented base, 3,095 sellers). Credit card dominates (avg 3.5 instalments).
- SQL cross-check matches Python revenue/orders exactly; monthly/category/state/RFM summaries each reconcile to R$13,221,498.11.

## Architecture
```mermaid
flowchart LR
  A[Olist raw CSVs<br/>9 tables, Kaggle] --> B[notebooks/analysis.py<br/>clean + KPI + RFM/cohort]
  B --> C[data/clean summaries]
  C --> D[pipeline/etl.py<br/>bronze→silver→gold + DQ gates]
  D --> E[(SQLite / Postgres warehouse)]
  C --> F[Streamlit + HTML dashboard]
  C --> G[Power BI guide + DAX]
  H[GitHub Actions daily] --> D
```

## Repository structure
| Path | Contents |
|---|---|
| `notebooks/analysis.py` | Reproducible analysis: KPIs, RFM, cohort, summaries, charts |
| `sql/queries.sql` | PostgreSQL core queries (revenue, trend, category, delivery, repeat) |
| `data/clean/` | Derived summary CSVs + `kpis.json` (raw data not redistributed) |
| `dashboard/` | Streamlit app + static HTML dashboard (state filter updates KPIs) |
| `pipeline/` | ETL with data-quality gates, audit table, incremental `--since` |
| `docs/ba-reports/` | BRD, FRD/KPI definitions, executive report, gap analysis, roadmap, UAT |
| `report/` | BA presentation (PPTX/PDF), report |
| `tests/` | Pipeline + dashboard tests |

## How to reproduce
1. Download the dataset from Kaggle (`olistbr/brazilian-ecommerce`) into `data/raw/` (9 CSVs).
2. `pip install -r requirements.txt`
3. `python notebooks/analysis.py` — regenerates `data/clean/` + `charts/` (or set `RAW_DIR`).
4. `python pipeline/etl.py` — loads gold tables to `data/warehouse.db`, runs 11 DQ checks.
5. `pytest tests/ -q`

## Dashboards
- Streamlit: `pip install -r dashboard/requirements.txt && streamlit run dashboard/app.py` (state filter drives Revenue/Orders/AOV KPIs).
- Static: open `dashboard/index.html` in a browser (state filter updates KPI cards).
- Power BI: follow `docs/powerbi-dashboard-guide.md` (star schema + DAX measures).

## Pipeline
Daily GitHub Actions workflow (`.github/workflows/pipeline.yml`, 02:30 UTC + manual dispatch) runs the idempotent ETL and tests; failures exit non-zero with an error annotation. See `docs/pipeline-architecture.md`. Note: CI needs `data/clean/` summaries committed (derived aggregates only — no raw data).

## BA deliverables
BRD → FRD/KPI definitions → stakeholder executive report → process/gap analysis → 90-day recommendations roadmap → UAT cases, in `docs/ba-reports/`, plus a 14-slide presentation in `report/`. QA audit: `docs/qa-review.md`. Changes: `CHANGELOG.md`.

## Limitations
2016–2018 Brazil only; anonymised; no cost/margin/marketing data (no ROI claims); revenue = delivered orders, item price excluding freight; RFM frequency is tie-heavy (97% single-order) so segments are directional; geolocation table profiled but not joined (zip-level duplicates would fan out orders).

## Licence & attribution
Data: Brazilian E-Commerce Public Dataset by Olist, via Kaggle, **CC BY-NC-SA 4.0** — non-commercial, attribution, share-alike. Raw CSVs are not redistributed in this repo; derived summaries are shared under the same terms. Analysis code and documents are the author's portfolio work.
