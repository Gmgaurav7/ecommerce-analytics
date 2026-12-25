# Resume bullets
- Analysed 99,441 real Olist marketplace orders (9 relational tables) with SQL + Python; quantified R$13.2M revenue, R$137 AOV, 3% repeat rate and delivery-review impact (2.57 late vs 4.29 on-time).
- Built RFM segmentation, cohort retention, category/seller/payment and monthly trend analyses; cross-validated SQL vs Python totals.
# Interview Q&A
Q: customer_id vs customer_unique_id? A: former is per-order, latter true identity — using wrong one inflates customers.
Q: Why delivered only? A: avoids counting cancelled/unfulfilled revenue; freight separated from item revenue.
Q: Biggest insight? A: late delivery destroys reviews; retention weak (3% repeat) despite scale.
