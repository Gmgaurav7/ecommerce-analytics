"""Olist Brazilian E-Commerce Analytics. Source Kaggle olistbr/brazilian-ecommerce, CC BY-NC-SA 4.0. Raw data not redistributed; download to data/raw/."""
import pandas as pd, numpy as np, matplotlib, os, json, sqlite3
matplotlib.use("Agg"); import matplotlib.pyplot as plt
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW=os.environ.get("RAW_DIR",os.path.join(BASE,"data","raw"))
def r(f): return pd.read_csv(os.path.join(RAW,f))
orders=r("olist_orders_dataset.csv"); items=r("olist_order_items_dataset.csv"); pay=r("olist_order_payments_dataset.csv")
rev=r("olist_order_reviews_dataset.csv"); cust=r("olist_customers_dataset.csv"); prod=r("olist_products_dataset.csv")
sell=r("olist_sellers_dataset.csv"); trans=r("product_category_name_translation.csv")
geo_rows=sum(1 for _ in open(os.path.join(RAW,"olist_geolocation_dataset.csv"),encoding="utf-8"))-1  # 9th table: profiled, not joined (zip-level duplicates would fan out orders)
for c in ["order_purchase_timestamp","order_delivered_customer_date","order_estimated_delivery_date","order_approved_at"]:
    orders[c]=pd.to_datetime(orders[c],errors="coerce")
delivered=orders[orders.order_status=="delivered"].copy()
oi=items.merge(delivered[["order_id","customer_id","order_purchase_timestamp","order_delivered_customer_date","order_estimated_delivery_date"]],on="order_id")
oi["revenue"]=oi.price; oi["gmv"]=oi.price+oi.freight_value
order_rev=oi.groupby("order_id").agg(revenue=("price","sum"),freight=("freight_value","sum"),items=("order_item_id","count"))
delivered["delivery_days"]=(delivered.order_delivered_customer_date-delivered.order_purchase_timestamp).dt.total_seconds()/86400
delivered["late"]=delivered.order_delivered_customer_date>delivered.order_estimated_delivery_date
kpi={"orders_total":len(orders),"delivered_orders":len(delivered),"date_min":str(orders.order_purchase_timestamp.min()),"date_max":str(orders.order_purchase_timestamp.max()),
"item_revenue_BRL":round(oi.price.sum(),2),"freight_BRL":round(oi.freight_value.sum(),2),"gmv_BRL":round(oi.gmv.sum(),2),
"aov_item_revenue_BRL":round(order_rev.revenue.mean(),2),"median_order_BRL":round(order_rev.revenue.median(),2),
"avg_items_per_order":round(order_rev["items"].mean(),2),"freight_share_gmv_pct":round(100*oi.freight_value.sum()/oi.gmv.sum(),2),
"cancelled_orders":int((orders.order_status=="canceled").sum()),"cancel_rate_pct":round(100*(orders.order_status=="canceled").mean(),2),
"avg_delivery_days":round(delivered.delivery_days.mean(),2),"median_delivery_days":round(delivered.delivery_days.median(),2),
"late_delivery_pct":round(100*delivered.late.mean(),2),"avg_review_score":round(rev.review_score.mean(),2),
"review_5star_pct":round(100*(rev.review_score==5).mean(),2),"sellers":sell.seller_id.nunique(),"products":prod.product_id.nunique()}
# customers via customer_unique_id
oc=delivered.merge(cust[["customer_id","customer_unique_id","customer_state"]],on="customer_id").merge(order_rev,on="order_id")
cu=oc.groupby("customer_unique_id").agg(orders=("order_id","nunique"),revenue=("revenue","sum"),last=("order_purchase_timestamp","max"))
kpi["unique_customers_delivered"]=len(cu); kpi["repeat_customer_pct"]=round(100*(cu.orders>1).mean(),2)
kpi["repeat_revenue_share_pct"]=round(100*cu[cu.orders>1].revenue.sum()/cu.revenue.sum(),2)
snap=oc.order_purchase_timestamp.max()+pd.Timedelta(days=1)
rfm=cu.assign(recency=(snap-cu["last"]).dt.days).rename(columns={"orders":"frequency","revenue":"monetary"})
for col,rev_ in [("recency",False),("frequency",True),("monetary",True)]:
    rfm[col+"_score"]=pd.qcut(rfm[col].rank(method="first"),5,labels=[5,4,3,2,1] if not rev_ else [1,2,3,4,5]).astype(int)
def seg(x):
    if x.recency_score>=4 and x.frequency_score>=4: return "Champions"
    if x.frequency_score>=4: return "Loyal"
    if x.recency_score>=4: return "Recent"
    if x.recency_score<=2 and x.frequency_score>=3: return "At Risk"
    if x.recency_score<=2: return "Lost/Hibernating"
    return "Regular"
rfm["segment"]=rfm.apply(seg,axis=1)
rfm_s=rfm.groupby("segment").agg(customers=("monetary","size"),revenue=("monetary","sum"),avg_recency=("recency","mean"),avg_frequency=("frequency","mean")).round(2).sort_values("revenue",ascending=False)
monthly=oi.set_index("order_purchase_timestamp").resample("M").agg(revenue=("price","sum"),orders=("order_id","nunique"),freight=("freight_value","sum")).round(2)
monthly["aov"]=(monthly.revenue/monthly.orders).round(2)
cat=oi.merge(prod[["product_id","product_category_name"]],on="product_id").merge(trans,on="product_category_name",how="left")
cat["product_category_name_english"]=cat["product_category_name_english"].fillna("unknown")  # keep revenue reconciled to KPI total
category=cat.groupby("product_category_name_english").agg(revenue=("price","sum"),items=("order_item_id","count"),orders=("order_id","nunique"),avg_price=("price","mean")).sort_values("revenue",ascending=False).round(2)
state=oc.groupby("customer_state").agg(revenue=("revenue","sum"),orders=("order_id","nunique"),customers=("customer_unique_id","nunique")).sort_values("revenue",ascending=False).round(2)
state["share_pct"]=(100*state.revenue/state.revenue.sum()).round(2)
payments=pay.merge(delivered[["order_id"]],on="order_id").groupby("payment_type").agg(value=("payment_value","sum"),txns=("order_id","count"),avg_installments=("payment_installments","mean")).sort_values("value",ascending=False).round(2)
seller=oi.groupby("seller_id").agg(revenue=("price","sum"),orders=("order_id","nunique"),items=("order_item_id","count")).sort_values("revenue",ascending=False).round(2)
kpi["top10_seller_revenue_share_pct"]=round(100*seller.head(10).revenue.sum()/seller.revenue.sum(),2)
# review vs late
rv=rev.merge(delivered[["order_id","late","delivery_days"]],on="order_id")
kpi["avg_review_late"]=round(rv[rv.late].review_score.mean(),2); kpi["avg_review_on_time"]=round(rv[~rv.late].review_score.mean(),2)
# cohort
c=oc.copy(); c["month"]=c.order_purchase_timestamp.dt.to_period("M"); first=c.groupby("customer_unique_id").month.min().rename("cohort"); c=c.join(first,on="customer_unique_id")
c["idx"]=(c.month-c.cohort).apply(lambda x:x.n); cohort=c.groupby(["cohort","idx"]).customer_unique_id.nunique().unstack(fill_value=0)
cohort_pct=(cohort.div(cohort[0],axis=0)*100).round(1)
# SQL cross-check
con=sqlite3.connect(":memory:"); oi[["order_id","price","freight_value"]].to_sql("oi",con,index=False)
s=con.execute("SELECT ROUND(SUM(price),2), COUNT(DISTINCT order_id) FROM oi").fetchone(); kpi["sql_revenue"]=s[0]; kpi["sql_orders"]=s[1]
for d in ["data/clean","charts"]: os.makedirs(f"{BASE}/{d}",exist_ok=True)
monthly.to_csv(f"{BASE}/data/clean/monthly_summary.csv"); category.to_csv(f"{BASE}/data/clean/category_summary.csv")
state.to_csv(f"{BASE}/data/clean/state_summary.csv"); payments.to_csv(f"{BASE}/data/clean/payment_summary.csv")
rfm_s.to_csv(f"{BASE}/data/clean/rfm_segments.csv"); cohort_pct.to_csv(f"{BASE}/data/clean/cohort_retention_pct.csv")
seller.head(50).to_csv(f"{BASE}/data/clean/top_sellers.csv"); json.dump(kpi,open(f"{BASE}/data/clean/kpis.json","w"),indent=2,default=str)
plt.figure(figsize=(10,4)); monthly.revenue.plot(marker="o"); plt.title("Monthly Item Revenue (BRL)"); plt.tight_layout(); plt.savefig(f"{BASE}/charts/monthly_revenue.png",dpi=150); plt.close()
plt.figure(figsize=(9,4)); category.head(10).revenue.plot(kind="bar"); plt.title("Top Categories by Revenue"); plt.tight_layout(); plt.savefig(f"{BASE}/charts/category_revenue.png",dpi=150); plt.close()
plt.figure(figsize=(8,4)); rfm_s.revenue.plot(kind="bar"); plt.title("RFM Segment Revenue"); plt.tight_layout(); plt.savefig(f"{BASE}/charts/rfm_segments.png",dpi=150); plt.close()
print(json.dumps(kpi,indent=2)); print(rfm_s); print(category.head()); print(payments)
