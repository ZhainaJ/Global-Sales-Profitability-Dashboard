# Technical Audit — Global-Sales-Profitability-Dashboard

_Audit date: 2026-12-06 · Scope: Phase 3.5 (business analytics: KPIs, data, documentation, visual design)_

## Initial condition
README, a dashboard screenshot and a CSV. The README headline figures (25,035 orders,
$12.64M sales, $1.47M profit, 11.6% margin) match the screenshot, but **not the data in
the repository**.

## Problems found
| # | Problem | Severity |
|---|---|---|
| 1 | **Data does not match the dashboard.** `SampleSuperstore.csv` is the US-only extract (9,994 rows, $2.30M sales, $286K profit, 12.5% margin). The dashboard uses Global Superstore (7 markets, $12.64M). The CSV also has no `Order ID` or `Order Date`, so neither the order KPI nor the monthly trend can be built from it. A reviewer who checks the numbers will find a $10M gap | High |
| 2 | README lists `data/` and `retail_analysis.twbx`, which do not exist | Medium |
| 3 | Badge link is a placeholder (`ВСТАВЬТЕ_ССЫЛКУ_НА_TABLEAU_PUBLIC`). The dashboard link carries session/tracking parameters (`:sid=`, `:redirect=auth`) | Medium |
| 4 | README claims "identifying high-margin product categories and underperforming markets", "geographic heatmaps" and "Top-N", but no category or profit analysis is shown or documented | Medium |
| 5 | 17 fully duplicated rows in the CSV. In Superstore these are distinct line items, but without an Order ID this cannot be confirmed | Low |

### Dashboard design (from `dashboard_preview.png`, to fix in Tableau)
| # | Issue | Fix in Tableau |
|---|---|---|
| D1 | KPI cards: titles are large and the values small and offset. The values should dominate | Value ~28–32 pt bold, label ~11 pt grey above it. Rename "KPI - Total Sales" → "Total Sales" |
| D2 | Mixed number formats: KPIs use comma decimals (`$12,64M`, Russian locale), while trend labels use `$555,312.00` | Set the workbook locale to English (File → Workbook Locale) and use one format: `$#,##0.0,,"M"` for KPIs, `$#,##0,"K"` for monthly labels |
| D3 | Market names "Apac", "Eu", "Us", "Emea" are wrongly capitalised (probably `PROPER()`) | Use the raw field or an alias: APAC, EU, US, EMEA, LATAM |
| D4 | Monthly trend: step line with a label on all 48 points, many overlapping and unreadable | Normal line, labels on the max and the latest month only. Cents are unnecessary |
| D5 | "Profitability" is in the title but only sales are charted | Add Profit/Margin by Category or Market (e.g. a bar coloured by margin, diverging palette) |

## Fixes made in the repository
* CSV moved to `data/SampleSuperstore_US.csv`, with a name that says what it is.
* `scripts/validate_kpis.py` recomputes the KPIs. It checks that the US total equals the
  dashboard's US bar ($2.30M ✓) and validates the data (no missing values, sales > 0,
  discount within 0–1).
* README rewritten:
  * dataset explained;
  * KPI formulas documented (`COUNTD`, margin as a ratio of sums);
  * broken links and nonexistent files removed;
  * a data-backed insight added: discounts above 20% turn margin negative, and Furniture is at 2.5%.

## Tests performed
* `python scripts/validate_kpis.py`: all checks pass; figures quoted in the README come from its output.
* The live Tableau link could not be checked from the audit environment (it needs JavaScript). Open it once to confirm.

## Remaining limitations / action items for the author
1. **Publish the full Global Superstore CSV** (or the `.twbx` workbook) so that the headline
   KPIs can be reproduced from the repository.
2. Apply design fixes D1–D5 in Tableau and replace `dashboard_preview.png`.
