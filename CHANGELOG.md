# Changelog
## 2026-12-25 — Senior BA QA audit
- Fixed category revenue reconciliation: uncategorised products now `unknown` (R$175,967.21); category/monthly/state/RFM all sum to R$13,221,498.11.
- Fixed reproducibility: analysis defaults to `data/raw/` (was `/tmp/olist`); 9th table (geolocation) profiled with documented non-join reason.
- Dashboard filters now drive KPI cards (HTML + Streamlit); Streamlit defaults to top-5 states by revenue.
- Pipeline: added 3 revenue-reconciliation DQ gates (11 checks total).
- SQL labelled PostgreSQL dialect; category query coalesces unknown.
- Presentation footer corrected to author name; dashboard embedded data refreshed.
- README rewritten (architecture, structure, reproduction, licence); added this changelog + `docs/qa-review.md`.
## 2026-12-25 — Initial build
- Olist analysis (SQL+Python), BA report suite, 14-slide presentation, dashboards, automated pipeline + GitHub Actions.
