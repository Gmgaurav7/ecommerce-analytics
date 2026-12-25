import json
from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"
st.set_page_config(page_title="Olist E-commerce Dashboard", layout="wide")
st.title("Olist E-commerce Analytics Dashboard")
st.caption("Delivered orders | BRL | Source: Olist Brazilian E-Commerce (CC BY-NC-SA 4.0)")

@st.cache_data
def load():
    kpis = json.loads((CLEAN/"kpis.json").read_text())
    return kpis, {n: pd.read_csv(CLEAN/f"{n}.csv") for n in
        ["monthly_summary","category_summary","state_summary","payment_summary","rfm_segments","top_sellers"]}

kpis, d = load()
monthly, cat, state, pay, rfm = d["monthly_summary"], d["category_summary"], d["state_summary"], d["payment_summary"], d["rfm_segments"]
monthly["order_purchase_timestamp"] = pd.to_datetime(monthly["order_purchase_timestamp"])

with st.sidebar:
    st.header("Filters")
    states = st.multiselect("State", sorted(state.customer_state), default=list(state.head(5).customer_state))
    top_n = st.slider("Top categories", 5, 20, 10)
    months = st.slider("Months shown", 6, len(monthly), min(24, len(monthly)))

sel_state = state[state.customer_state.isin(states)] if states else state
rev_f, ord_f = sel_state.revenue.sum(), sel_state.orders.sum()
st.caption(f"KPIs below reflect selected states ({len(states) or 27} of 27); delivery/review KPIs are marketplace-wide.")
c = st.columns(5)
c[0].metric("Revenue (selected states)", f"R$ {rev_f:,.0f}")
c[1].metric("Delivered orders (selected)", f"{ord_f:,.0f}")
c[2].metric("AOV (selected)", f"R$ {rev_f/ord_f:,.2f}" if ord_f else "—")
c[3].metric("Late delivery", f"{kpis['late_delivery_pct']:.2f}%")
c[4].metric("Repeat customers", f"{kpis['repeat_customer_pct']:.2f}%")
c = st.columns(4)
c[0].metric("Avg delivery days", kpis["avg_delivery_days"])
c[1].metric("Avg review", kpis["avg_review_score"])
c[2].metric("Review: late vs on-time", f"{kpis['avg_review_late']} vs {kpis['avg_review_on_time']}")
c[3].metric("Cancel rate", f"{kpis['cancel_rate_pct']}%")

st.subheader("Revenue trend"); st.line_chart(monthly.tail(months).set_index("order_purchase_timestamp")[["revenue"]])
st.subheader("Orders trend"); st.bar_chart(monthly.tail(months).set_index("order_purchase_timestamp")[["orders"]])
a,b = st.columns(2)
with a:
    st.subheader("Top categories by revenue"); st.bar_chart(cat.head(top_n).set_index("product_category_name_english")[["revenue"]])
with b:
    st.subheader("Revenue by state (filtered)"); st.bar_chart(state[state.customer_state.isin(states)].set_index("customer_state")[["revenue"]])
a,b = st.columns(2)
with a:
    st.subheader("Payment mix"); st.bar_chart(pay.set_index("payment_type")[["value"]]); st.dataframe(pay, use_container_width=True)
with b:
    st.subheader("RFM segments"); st.bar_chart(rfm.set_index("segment")[["revenue"]]); st.dataframe(rfm, use_container_width=True)
st.subheader("Top sellers"); st.dataframe(d["top_sellers"], use_container_width=True)
st.info("Insight: late delivery review 2.57 vs 4.29 on-time; repeat customers only 3.00% — delivery reliability + retention are priority levers.")
