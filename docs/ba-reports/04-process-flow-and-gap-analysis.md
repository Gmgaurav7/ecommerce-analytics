# Process Flow & Gap Analysis
## Olist Marketplace | v1.0, 25 Dec 2026

## As-is order-to-review process
```mermaid
flowchart LR
  A[Customer orders] --> B[Payment approved<br/>card 3.5 instalments avg / boleto]
  B --> C[Seller dispatch<br/>3,095 sellers]
  C --> D[Carrier delivery<br/>avg 12.56d, median 10.22d]
  D --> E{On time?}
  E -- Yes 91.89% --> F[Review 4.29]
  E -- No 8.11% --> G[Review 2.57]
  F --> H[Repeat? only 3.00%]
  G --> H
```
Cancellation exit: 625 orders (0.63%).

## Gap analysis
| # | Gap | Evidence | Impact | Root-cause hypothesis |
|---|---|---|---|---|
| G1 | Late delivery | 8.11% late, review −1.72 stars | Satisfaction, repeat | Estimates optimistic; seller/carrier variance across 3,095 sellers |
| G2 | No retention loop | Repeat 3.00%, cohort <1% | Acquisition-dependent growth | No CRM triggers, post-purchase journey |
| G3 | Small baskets | 1.14 items, median R$86.57 | AOV ceiling | No bundling; freight per item discourages adds |
| G4 | Freight burden | 14.26% of GMV | Conversion, repeat | Distance (SP 38% revenue vs national spread), no thresholds |
| G5 | Quality control at scale | Top-10 sellers 13.27% | Inconsistent experience | Fragmented base, weak seller scorecards |
| G6 | Data gaps | No margin/ads/cost | Can't judge ROI | Instrumentation not in dataset |

## To-be process (target)
Realistic promise date at checkout → seller dispatch SLA with alerts → proactive delay notification + recovery offer → review prompt → segmented retention trigger (Recent/Champions first) → bundle/free-freight threshold test. Targets are proposals for stakeholders, not measured results: late <4%, repeat >6% within two quarters of launch, review gap <0.8 stars.
