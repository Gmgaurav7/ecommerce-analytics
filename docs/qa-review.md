# QA Review — Senior BA Audit (25 Dec 2026)
## Issues found & fixed
| # | Issue | Severity | Fix |
|---|---|---|---|
| 1 | Category revenue summed R$13,045,531 — R$175,967 short (null categories dropped) | High | `unknown` category in Python + SQL COALESCE; now reconciles exactly |
| 2 | `analysis.py` defaulted raw path to `/tmp/olist` — not reproducible from repo | High | Defaults to `data/raw/`, `RAW_DIR` override kept |
| 3 | "9 tables" claimed but geolocation never touched | Medium | Profiled row count; documented why not joined (fan-out risk) |
| 4 | HTML dashboard filter only changed insight text | Medium | Filter updates Revenue/Orders/AOV KPI cards; embedded data refreshed |
| 5 | Streamlit KPIs ignored state filter; default states alphabetical | Medium | KPIs reflect selected states; default top-5 by revenue; scope caption added |
| 6 | SQL claimed SQLite-compatible but uses DATE_TRUNC/EXTRACT | Low | Labelled PostgreSQL dialect |
| 7 | Presentation footer said "The Vishwa Files" (wrong brand) | Medium | Corrected to author name on all slides |
| 8 | Pipeline DQ had no reconciliation vs KPI total | Medium | +3 reconciliation gates (11 checks) |
| 9 | README thin: no architecture/structure/reproduction/licence detail | Medium | Rewritten with badges, TOC, mermaid architecture |
## Checks passed
- [x] Numbers consistent across README, BA reports, presentation, dashboard, SQL, Python (revenue R$13,221,498.11; 96,478 delivered; AOV R$137.04; repeat 3.00%; late 8.11%; review 2.57 vs 4.29)
- [x] Monthly/category/state/RFM summaries each reconcile to KPI revenue (diff R$0.00)
- [x] Analysis re-run from raw data; pipeline full + `--since 2018-01-01` incremental pass, 11/11 DQ
- [x] Tests pass (2/2 direct run; pytest installed in CI)
- [x] Dashboard filter logic verified (SP: R$5,067,633 / 40,501 orders / AOV R$125.12)
- [x] PPTX opens, 14 slides, numbers spot-checked; PDFs present
- [x] No broken relative links in Markdown; no TODO/placeholder text
- [x] Licence: CC BY-NC-SA 4.0 attributed; raw data gitignored/not redistributed
- [x] Resume claims honest: delivered-only revenue, no margin/ROI claims, RFM caveat stated
## Remaining limitations / commit checklist
- GitHub repo still needs: `data/clean/` summaries + `charts/` + `dashboard/requirements.txt` + updated files from this audit, otherwise CI pipeline and Streamlit cannot run from a fresh clone.
- Power BI dashboard is a build guide + DAX, not a .pbix (Power BI Service needs work/school account).
- Cohort/RFM directional only (97% single-order customers).
- Presentation PDF should be re-exported after footer fix before sharing externally.
