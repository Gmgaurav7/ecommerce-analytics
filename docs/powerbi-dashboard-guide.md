# Power BI Dashboard Guide — Olist E-commerce
## Data model
Import `data/clean/*.csv` (or warehouse `gold_*` tables). Star schema: fact monthly/category/state/payment/RFM summaries; dim Month, Category, State, Segment. Mark Month table as date table.
## Pages
1. Executive: KPI cards Revenue, Orders, AOV, Late %, Repeat %, Avg Review; revenue trend line; category bar.
2. Operations: delivery days, late % gauge, review late (2.57) vs on-time (4.29) bar, state map/bar.
3. Customer: RFM segment revenue/customers, repeat 3.00%, cohort heatmap (conditional formatting).
4. Payments & Sellers: payment mix donut, installments, top-10 sellers table (13.27% share).
Slicers: Month, State, Category, Segment. Drill-through Category -> sellers.
## DAX measures
```DAX
Total Revenue = SUM(category_summary[revenue])
Total Orders = SUM(monthly_summary[orders])
AOV = DIVIDE([Total Revenue], [Total Orders])
Revenue MoM % = VAR Prev = CALCULATE([Total Revenue], DATEADD(monthly_summary[order_purchase_timestamp], -1, MONTH)) RETURN DIVIDE([Total Revenue]-Prev, Prev)
Category Share % = DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(category_summary)))
Late Delivery % = 0.0811  -- replace with fact_orders measure when raw loaded: DIVIDE(COUNTROWS(FILTER(orders, orders[late]=1)), COUNTROWS(orders))
Repeat Customer % = 0.03
Avg Review = AVERAGE(reviews[review_score])
```
Format BRL currency, % 2dp, conditional formatting late>8% red, review<3 red. Publish to Power BI Service, schedule refresh after pipeline run, set data alerts Late % > 10%.
