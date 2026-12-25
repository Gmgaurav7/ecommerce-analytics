# Functional Requirements & KPI Definitions
## Olist E-commerce Analytics | v1.0, 25 Dec 2026

## Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-1 | Load 9 Olist tables from `data/raw/` (Kaggle download, not redistributed) | Must |
| FR-2 | Filter revenue to `order_status='delivered'` (96,478 of 99,441) | Must |
| FR-3 | Join items→orders→customers/products/sellers/payments/reviews without row multiplication | Must |
| FR-4 | Compute KPIs below in Python and SQL; assert equality | Must |
| FR-5 | Output clean summary CSVs, charts, report, BA suite | Must |
| FR-6 | Flag data-quality issues (missing timestamps, untranslated categories) | Should |

## KPI definitions (formula = value)
| KPI | Formula | Value |
|---|---|---|
| Item revenue | Σ price, delivered | R$13,221,498.11 |
| Freight | Σ freight_value, delivered | R$2,198,275.64 |
| GMV | revenue + freight | R$15,419,773.75 |
| AOV | revenue / delivered orders | R$137.04 (median R$86.57) |
| Items/order | items / delivered orders | 1.14 |
| Freight share | freight / GMV | 14.26% |
| Cancel rate | cancelled / total orders (625/99,441) | 0.63% |
| Avg delivery | mean(delivered − purchase) days | 12.56 (median 10.22) |
| Late % | delivered > estimated / delivered | 8.11% |
| Review score | mean review_score | 4.09; 5-star 57.78% |
| Late vs on-time review | mean score by late flag | 2.57 vs 4.29 |
| Repeat customer % | unique customers >1 delivered order / 93,358 | 3.00% |
| Repeat revenue share | revenue from repeat customers / revenue | 5.51% |
| Top-10 seller share | Σ top-10 seller revenue / revenue | 13.27% (3,095 sellers) |
| Cohort retention | customers active in month n / cohort size | mostly <1% after month 0 |
| RFM | recency/frequency/monetary quintiles on customer_unique_id | see rfm_segments.csv; frequency tie-heavy |

## Business rules
BR-K1 Price ≠ payment_value (installments/vouchers); use price for revenue. BR-K2 One order may have many items/payments/reviews — aggregate before joining. BR-K3 Late = delivered date after estimated date. BR-K4 Currency BRL, no FX conversion.

## Non-functional
Reproducible (`python notebooks/analysis.py`), licence-compliant (CC BY-NC-SA, attribution, no raw redistribution), documented limitations.
