# Business Requirements Document (BRD)
## Project 2 — E-commerce Analytics, Olist Brazilian Marketplace
**Author:** Gaurav Mishra, Data Analyst | **Version:** 1.0 | **Date:** 25 Dec 2026
**Source data:** Kaggle `olistbr/brazilian-ecommerce`, CC BY-NC-SA 4.0, real anonymised orders 4 Sep 2016–17 Oct 2018. Raw data not redistributed.

## 1. Executive summary
Analyse 99,441 orders (96,478 delivered) across 9 linked tables to explain revenue, customer retention, delivery reliability and category/seller performance, and to produce decision-ready recommendations. Item revenue R$13,221,498.11; GMV incl. freight R$15,419,773.75.

## 2. Business objectives
| ID | Objective | Success measure |
|---|---|---|
| BO-1 | Quantify revenue quality (AOV, freight burden) | KPI definitions agreed, SQL=Python |
| BO-2 | Diagnose low repeat purchase | Repeat % and cohort retention measured |
| BO-3 | Link delivery performance to satisfaction | Late % vs review score quantified |
| BO-4 | Identify category/seller concentration risk | Top category/seller shares |
| BO-5 | Prioritise 90-day actions | Roadmap with impact/effort |

## 3. Stakeholders (RACI)
| Stakeholder | Interest | Role |
|---|---|---|
| Marketplace leadership | Growth, GMV, retention | Accountable |
| Category management | health_beauty, watches_gifts focus | Responsible |
| Logistics/Operations | 12.56d avg delivery, 8.11% late | Responsible |
| Seller success | 3,095 sellers, top-10 = 13.27% revenue | Consulted |
| Customer experience | Review 4.09, late 2.57 vs on-time 4.29 | Consulted |
| Data/Analytics (BA) | Definitions, validation, reporting | Responsible |
| Finance | Freight 14.26% of GMV, payments mix | Informed |

## 4. Scope
**In:** delivered-order revenue, AOV, items/order, freight, payments/installments, categories, states, sellers, delivery/lateness, reviews, repeat/RFM/cohort, cancellations.
**Out:** margin/profit (no cost data), marketing attribution (no ads data), live operations, pricing decisions, personal data (anonymised), post-2018 performance.

## 5. Business requirements
- BR-1 Single revenue definition: delivered orders, item price only; freight reported separately.
- BR-2 Customer identity = `customer_unique_id`, not per-order `customer_id`.
- BR-3 Every KPI reproducible in SQL and Python with exact cross-check.
- BR-4 Findings must state limitations; no fabricated metrics.
- BR-5 Recommendations ranked impact/effort with owner and KPI to move.

## 6. Assumptions & constraints
2016–18 Brazil only; anonymised; 97% single-order customers make RFM frequency tie-heavy; review text Portuguese, score used; delivered-only revenue understates gross demand; no cost/margin/ads data, so no ROI claims.

## 7. Risks
Stale data misapplied to today; repeat-rate misread (marketplace buyers may return via other channels); late-delivery correlation ≠ sole cause of low reviews; category translation gaps.

## 8. Acceptance criteria
Numbers trace to `data/clean/kpis.json`; SQL revenue R$13,221,498.11 = Python; documents in `docs/ba-reports/`; executive PDF issued.
