# E-commerce Analytics — Olist Brazilian Marketplace
End-to-end SQL + Python analysis of ~100k real anonymised Olist orders (2016–2018).
**Source:** Kaggle `olistbr/brazilian-ecommerce`, CC BY-NC-SA 4.0. Raw CSVs are gitignored (not redistributed); download from Kaggle into `data/raw/`, then `python notebooks/analysis.py`.
## Key findings
- 99,441 orders; 96,478 delivered; item revenue R$13.22M, freight R$2.20M (14.26% of GMV), AOV R$137.04 (median R$86.57).
- Repeat customers only 3.00% (5.51% revenue) — acquisition-heavy marketplace; retention is the opportunity.
- Avg delivery 12.56 days, 8.11% late; late orders review 2.57 vs 4.29 on-time — delivery reliability drives satisfaction.
- Top categories: health_beauty, watches_gifts, bed_bath_table. Credit card dominates payments (avg 3.5 installments).
- Cancel rate 0.63%. Top-10 sellers = 13.27% revenue (fragmented seller base, 3,095 sellers).
SQL cross-check matches Python revenue/orders exactly. See report/, charts/, data/clean/.
