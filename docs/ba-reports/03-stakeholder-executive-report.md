# Stakeholder Executive Report
## Olist E-commerce Analytics | 25 Dec 2026 | Gaurav Mishra

## Headline
A growing, acquisition-heavy marketplace: 96,478 delivered orders, R$13.22M item revenue, but only 3.00% repeat customers and delivery lateness strongly associated with poor reviews (2.57 late vs 4.29 on-time).

## KPI dashboard
Orders 99,441 · Delivered 96,478 · AOV R$137.04 · Freight 14.26% GMV · Cancel 0.63% · Delivery 12.56d, 8.11% late · Review 4.09 · Repeat 3.00% · Sellers 3,095 · Products 32,951

## Findings
1. **Retention is the gap.** 93,358 unique delivered customers; repeat buyers contribute just 5.51% of revenue; cohort retention after month 0 is mostly below 1%. Growth depends on new buyers.
2. **Delivery reliability drives satisfaction.** 8.11% late; late review 2.57 vs 4.29 on-time (−1.72 stars). Median delivery 10.22d, mean 12.56d (long tail).
3. **Basket is small.** 1.14 items/order; median order R$86.57 vs mean R$137.04 — high-value orders pull the mean.
4. **Categories:** health_beauty R$1.23M (8,647 orders), watches_gifts R$1.17M (avg price R$199.04), bed_bath_table R$1.02M. Top-3 ≈ 25.9% of revenue (derived from category_summary.csv).
5. **Geography concentrated:** SP 38.33% of revenue (R$5.07M), RJ 13.31%, MG 11.74% — top-3 states 63.38%.
6. **Payments:** credit card R$12.10M across 74,586 transactions, avg 3.5 installments; boleto R$2.77M (19,191). Installments matter for conversion.
7. **Seller base fragmented:** top-10 sellers only 13.27% of revenue — low concentration risk, harder quality control.
8. **Trend:** monthly delivered revenue rose from R$111,798 (Jan 2017, 750 orders) to ~R$0.84–0.99M/month in late 2017–2018, peaking R$987,765 in Nov 2017 (7,289 orders). Early 2016 months are near-empty (launch/ramp), interpret cautiously.
9. **RFM:** Champions 14,871 customers / R$2.24M; Recent 22,472 / R$3.15M; Lost/Hibernating 14,986 / R$2.11M. Frequency scores tie-heavy (97% single order) — use recency/monetary mainly.

## Root causes (hypotheses to validate, not proven)
Optimistic delivery estimates and/or seller dispatch delays; no retention programme/CRM triggers; single-item baskets (no bundling/cross-sell); freight cost (14.26% GMV) discouraging repeat/multi-item orders.

## Decisions asked of stakeholders
Approve delivery-SLA and estimate-accuracy programme; approve retention pilot for Recent/Champions; approve freight/bundle experiment. See 90-day roadmap.

## Limitations
2016–18 Brazil, anonymised, no margin/ads data; correlation, not causation, for lateness→reviews.
