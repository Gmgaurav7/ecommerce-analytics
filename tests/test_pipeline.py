import json, sqlite3, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def test_pipeline_runs_and_loads():
    out = subprocess.run([sys.executable, "pipeline/etl.py"], cwd=ROOT, capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    result = json.loads(out.stdout.strip().splitlines()[-1]); assert result["status"] == "success"
    con = sqlite3.connect(ROOT/"data/warehouse.db")
    tables = {r[0] for r in con.execute("select name from sqlite_master where type='table'")}
    assert {"gold_monthly_summary","gold_category_summary","gold_rfm_segments","pipeline_runs"} <= tables
    assert con.execute("select count(*) from gold_category_summary").fetchone()[0] > 10
def test_dashboard_files_exist():
    assert (ROOT/"dashboard/app.py").exists() and (ROOT/"dashboard/index.html").exists()
    assert "item_revenue_BRL" in (ROOT/"dashboard/index.html").read_text()
