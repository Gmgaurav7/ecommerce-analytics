"""Company-style ETL: extract -> bronze -> silver (clean/typed) -> gold (KPI tables) -> warehouse.
Idempotent: each run rebuilds gold tables atomically and records a run row; re-running same input
produces same output. Incremental-ready: pass --since YYYY-MM-DD to filter monthly facts.
SQLite by default; set DATABASE_URL=postgresql://... (requires psycopg2) for Postgres.
"""
import argparse, hashlib, json, logging, os, sqlite3, sys
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("olist-pipeline")

def load_config():
    return json.loads((ROOT/"pipeline/config.json").read_text())

def extract(cfg):
    """Bronze: land source files unchanged with checksum manifest."""
    src = ROOT/cfg["source_dir"]; bronze = {}
    for name in cfg["tables"]:
        p = src/f"{name}.csv"
        if not p.exists(): raise FileNotFoundError(f"Missing source {p} (download Olist raw / run notebooks/analysis.py)")
        bronze[name] = pd.read_csv(p)
        log.info("bronze %s rows=%s sha256=%s", name, len(bronze[name]), hashlib.sha256(p.read_bytes()).hexdigest()[:12])
    kpis = json.loads((src/"kpis.json").read_text())
    return bronze, kpis

def transform(bronze, since=None):
    """Silver: type/null handling. Gold: dashboard-ready aggregates."""
    silver = {}
    for name, df in bronze.items():
        df = df.drop_duplicates().copy()
        for c in df.columns:
            if df[c].dtype == object:
                df[c] = df[c].astype(str).str.strip().replace({"nan": None, "": None})
        silver[name] = df
    gold = dict(silver)
    m = gold["monthly_summary"].copy()
    m["order_purchase_timestamp"] = pd.to_datetime(m["order_purchase_timestamp"])
    if since: m = m[m["order_purchase_timestamp"] >= since]
    m["revenue_mom_pct"] = m["revenue"].pct_change().mul(100).round(2)
    gold["monthly_summary"] = m
    gold["category_summary"] = gold["category_summary"].assign(revenue_share_pct=lambda x: (x.revenue/x.revenue.sum()*100).round(2))
    return silver, gold

def quality_checks(gold, kpis, cfg):
    checks = []
    def check(name, ok, detail): checks.append({"check":name,"passed":bool(ok),"detail":str(detail)})
    for k in cfg["quality"]["required_kpis"]: check(f"kpi_present:{k}", k in kpis, kpis.get(k))
    check("revenue_floor", kpis["item_revenue_BRL"] >= cfg["quality"]["min_revenue"], kpis["item_revenue_BRL"])
    check("late_pct_sane", 0 <= kpis["late_delivery_pct"] <= cfg["quality"]["max_late_pct"], kpis["late_delivery_pct"])
    check("monthly_not_empty", len(gold["monthly_summary"]) > 0, len(gold["monthly_summary"]))
    check("category_revenue_positive", (gold["category_summary"].revenue > 0).all(), gold["category_summary"].revenue.min())
    check("no_duplicate_categories", gold["category_summary"].product_category_name_english.is_unique, "unique")
    for tbl in ["monthly_summary","category_summary","state_summary","rfm_segments"]:
        total = round(float(gold[tbl].revenue.sum()),2) if tbl!="monthly_summary" or True else 0
        # monthly may be --since filtered, so only reconcile full-history tables
        if tbl != "monthly_summary":
            check(f"revenue_reconciles:{tbl}", abs(total-kpis["item_revenue_BRL"])<1.0, f"{total} vs {kpis['item_revenue_BRL']}")
    failed = [c for c in checks if not c["passed"]]
    for c in checks: log.info("DQ %s %s %s", "PASS" if c["passed"] else "FAIL", c["check"], c["detail"])
    if failed: raise ValueError(f"Data quality failed: {failed}")
    return checks

def load(gold, kpis, checks, cfg):
    url = os.getenv(cfg["postgres_env"], "")
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if url.startswith("postgres"):
        from sqlalchemy import create_engine
        engine = create_engine(url)
        for name, df in gold.items(): df.to_sql(f"gold_{name}", engine, if_exists="replace", index=False)
        pd.DataFrame([{"run_id":run_id,"status":"success","kpis":json.dumps(kpis)}]).to_sql("pipeline_runs", engine, if_exists="append", index=False)
        log.info("loaded to Postgres run=%s", run_id); return run_id
    db = ROOT/cfg["warehouse"]; db.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db) as con:
        for name, df in gold.items(): df.to_sql(f"gold_{name}", con, if_exists="replace", index=False)
        pd.DataFrame([{"run_id":run_id,"finished_at":datetime.now(timezone.utc).isoformat(),"status":"success",
                       "checks_passed":len(checks),"revenue":kpis["item_revenue_BRL"]}]).to_sql("pipeline_runs", con, if_exists="append", index=False)
    log.info("loaded to %s run=%s", db, run_id); return run_id

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--since"); args = ap.parse_args()
    cfg = load_config()
    try:
        bronze, kpis = extract(cfg); silver, gold = transform(bronze, args.since)
        checks = quality_checks(gold, kpis, cfg); run_id = load(gold, kpis, checks, cfg)
        print(json.dumps({"status":"success","run_id":run_id,"tables":{k:len(v) for k,v in gold.items()},"checks":len(checks)}))
    except Exception as e:
        log.exception("PIPELINE FAILED — alert stakeholder: %s", e); sys.exit(1)

if __name__ == "__main__": main()
