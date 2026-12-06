# Retail Sales & Profitability Dashboard (Tableau)

[![Tableau Public](https://img.shields.io/badge/Tableau-Interactive_Dashboard-orange?style=for-the-badge&logo=tableau)](https://public.tableau.com/views/Superstole/ExecutiveOverview2)

An executive-style Tableau dashboard for the **Global Superstore** retail data set
(2011–2014, 7 markets). It tracks sales, profit, margin, market performance and the
monthly sales trend.

![Dashboard preview](dashboard_preview.png)

## Key metrics (whole data set)
| KPI | Value | Tableau calculation |
|---|---|---|
| Total sales | $12.64M | `SUM([Sales])` |
| Total profit | $1.47M | `SUM([Profit])` |
| Orders | 25,035 | `COUNTD([Order ID])` (an order can have several line items) |
| Profit margin | 11.6% | `SUM([Profit]) / SUM([Sales])` (ratio of sums, not average of row margins) |

**Sales by market:** APAC $3.59M · EU $2.94M · US $2.30M · LATAM $2.16M · EMEA $0.81M ·
Africa $0.78M · Canada $0.07M. Sales grew steadily from 2011 to 2014 with a year-end peak
each year.

## Deeper look: US market (data included in this repo)
`data/SampleSuperstore_US.csv` is the US-market extract (9,994 line items, $2.30M sales,
which matches the US bar above). Run `python scripts/validate_kpis.py` to recompute these figures:

* **Furniture barely breaks even.** Its margin is 2.5%, versus ~17% for Technology and Office Supplies.
  Tables (−$17.7K) and Bookcases (−$3.5K) lose money.
* **Discounts above 20% destroy profit.** Margin is 29.5% with no discount, 11.9% at 1–20%,
  −15.3% at 21–40% and −77.4% above 40%.
* 18.7% of line items are sold at a loss.

**Recommendation:** cap discounts at 20% (especially on Furniture), and review pricing and
shipping costs for Tables and Bookcases.

## Repository structure
* `dashboard_preview.png`: screenshot of the dashboard.
* `data/SampleSuperstore_US.csv`: US-market extract used for the deeper analysis.
* `scripts/validate_kpis.py`: recomputes KPIs from the CSV and checks them against the dashboard.
* `AUDIT.md`: technical audit and dashboard improvement notes.

## Interactive dashboard
👉 **[Open the live dashboard on Tableau Public](https://public.tableau.com/views/Superstole/ExecutiveOverview2)**
