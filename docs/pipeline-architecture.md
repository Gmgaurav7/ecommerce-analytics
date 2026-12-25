# Pipeline Architecture — Company-Style Automated Data Flow
## Flow
Sources (Olist raw CSV/API/DB in production) -> **Bronze** (raw landed unchanged + checksum manifest) -> **Silver** (typed, deduped, null-handled) -> **Gold** (KPI aggregates: monthly/category/state/payment/RFM/sellers) -> Warehouse (SQLite local / Postgres via `DATABASE_URL`) -> Dashboards (Streamlit, HTML, Power BI).
## Design principles
- **Idempotent:** re-running same input rebuilds gold tables to identical state; `pipeline_runs` audit row per run.
- **Incremental:** `--since YYYY-MM-DD` filters monthly facts; in production use watermark on `order_purchase_timestamp` + upsert by order_id.
- **Data quality gates:** required KPIs, revenue floor, late-% sanity, uniqueness, positivity (`pipeline/etl.py: quality_checks`); failure stops load, no partial gold publish.
- **Logging/alerts:** structured logs per stage/check; GitHub Actions failure step raises error annotation (wire to Slack/email webhook in production).
- **Config-driven:** `pipeline/config.json` tables/thresholds/warehouse; secrets only via env (`DATABASE_URL`), never in repo.
- **Scheduling:** GitHub Actions daily 02:30 UTC + manual `workflow_dispatch` with optional `since`.
- **Environments:** dev SQLite -> staging Postgres -> prod warehouse (Snowflake/BigQuery) + dbt models/Airflow in larger companies; same bronze/silver/gold contract.
## Run
```bash
pip install pandas pytest
python pipeline/etl.py                 # full load
python pipeline/etl.py --since 2018-01-01
pytest tests/ -q
streamlit run dashboard/app.py         # pip install -r dashboard/requirements.txt
# or open dashboard/index.html
```
## Failure playbook
Check Actions log -> DQ check name -> source file freshness/checksum -> fix source/config -> re-run (safe: idempotent) -> verify `pipeline_runs` + dashboard KPI vs kpis.json.
