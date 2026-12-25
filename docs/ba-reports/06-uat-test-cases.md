# UAT Test Cases
## Olist E-commerce Analytics | v1.0, 25 Dec 2026
Entry: raw CSVs in `data/raw/` from Kaggle. Exit: all Must cases pass, SQL=Python.

| ID | Scenario | Steps | Expected | Priority |
|---|---|---|---|---|
| UAT-01 | Row counts | Load 9 tables | orders 99,441; items 112,650 | Must |
| UAT-02 | Delivered filter | Filter status | 96,478 delivered; 625 cancelled (0.63%) | Must |
| UAT-03 | Revenue | Σ price delivered, Python & SQL | Both R$13,221,498.11 | Must |
| UAT-04 | GMV/AOV | revenue+freight; /orders | R$15,419,773.75; AOV R$137.04 | Must |
| UAT-05 | Customer identity | Count customer_unique_id delivered | 93,358; repeat 3.00% | Must |
| UAT-06 | Join integrity | Items→orders join | No revenue duplication; 1.14 items/order | Must |
| UAT-07 | Late flag | delivered > estimated | Late 8.11%; reviews 2.57 vs 4.29 | Must |
| UAT-08 | Category rollup | Σ category revenue | health_beauty top R$1,233,131.72 | Should |
| UAT-09 | Payments | Group payment_type | credit_card 74,586 txns, avg 3.5 instalments | Should |
| UAT-10 | RFM/cohort | Run segmentation | Segments sum to 93,358 customers | Should |
| UAT-11 | Licence | Inspect repo | No raw CSVs committed; attribution present | Must |
| UAT-12 | Reproducibility | Clean run analysis.py | Same kpis.json values | Must |

Defect rule: any KPI mismatch = fail, investigate join/filter before sign-off. Sign-off: BA + stakeholder.
