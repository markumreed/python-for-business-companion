# HarborPoint Retail Group: master data dictionary

**All organizations, people, and records in these files are fictional.** The data is
synthetic, produced by `scripts/make_datasets.py` (seed 20260101). It describes no real
company, customer, or market, and nothing in it is evidence about any real population.

This dictionary is the single authority for column meanings, units, keys, and business
measures. Chapters, cases, notebooks, and assessments must use these definitions. If a
definition changes, change it here first, then everywhere it is used.

## Folders

| Folder | What it holds | Who changes it |
| :--- | :--- | :--- |
| `synthetic/` | The internally consistent records for 2026 ("as they really are") | The generator only |
| `raw/` | The same records as HarborPoint's systems delivered them, with known problems | The generator only |
| `clean/` | Output of the book's documented cleaning scripts (Chapter 7 onward) | Cleaning scripts only |
| `small/` | Small teaching files you can check by hand | The generator only |

Never edit a CSV by hand, and never overwrite a raw file with a cleaned one.

## Organization facts used by the data

- **Reporting period of the extracts:** January 1 to December 10, 2026. The extract was run
  on Friday, December 11, 2026, so **December 2026 is a partial month**.
- **Fiscal year:** HarborPoint's fiscal year starts February 1. FY2025 runs February 1, 2025
  to January 31, 2026; FY2026 runs February 1, 2026 to January 31, 2027. Fiscal quarters:
  Q1 = Feb–Apr, Q2 = May–Jul, Q3 = Aug–Oct, Q4 = Nov–Jan.
- **Stores:** eight physical stores in four regions, plus the website (`WEB`). Canyon Gate
  (`S08`) opened on **August 15, 2026**. All physical stores were closed on Thanksgiving
  (November 26, 2026). Bayview (`S05`) and Palm Court (`S06`) were closed on September 29–30,
  2026, because of a storm.
- **Marketplace:** a third-party marketplace channel launched in July 2026. Its sales are
  not in the transaction files; they appear only in `finance.csv`.
- **Prices:** `unit_price` is the list price before discounts and before sales tax.
  HarborPoint did not change list prices during 2026. Money amounts are recorded to the
  cent; when a discount works out to a fraction of a cent, the register rounds to the
  nearest cent, and an exact half cent is rounded up. Sales tax is not recorded in these
  files. Online orders ship free; shipping is a HarborPoint expense (`shipments.csv`).
- **Money** is in U.S. dollars except in `finance.csv`, which is in **thousands of U.S.
  dollars**.

## Tables and keys

| File | One row is | Primary key | Foreign keys |
| :--- | :--- | :--- | :--- |
| `stores.csv` | a store (or the website) | `store_id` | |
| `products.csv` | a product | `product_id` | `supplier_id` → suppliers |
| `suppliers.csv` | a supplier | `supplier_id` | |
| `customers.csv` | a loyalty member | `customer_id` | `home_store_id` → stores |
| `sales.csv` | a **transaction line** | `line_id` | `store_id`, `product_id`, `customer_id` |
| `sales_export.csv` | a transaction line, with product and store attributes added | `line_id` | as `sales.csv` |
| `orders.csv` | an online order | `order_id` | `customer_id`; `order_id` = `sales.transaction_id` for `WEB` lines |
| `shipments.csv` | a shipment (one per supplier in an order) | `shipment_id` | `order_id` → orders, `supplier_id` → suppliers |
| `campaigns.csv` | a campaign-week | (`campaign_id`, `week_start`) | |
| `inventory.csv` | a product at a distribution center on a snapshot date | (`product_id`, `location_id`, `snapshot_date`) | `product_id` → products |
| `finance.csv` | a business unit in a month | (`period`, `business_unit`) | |

A **transaction** can have several **lines**: `transaction_id` repeats within `sales.csv`.
An **order** can have several **shipments**: `order_id` repeats within `shipments.csv`. A
**customer** can buy many times: `customer_id` repeats. None of these repeats is an error.

## Column definitions

### stores.csv

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| store_id | Store identifier | text | | S01–S08, WEB | never missing |
| store_name | Store name | text | | | never missing |
| region | Sales region | text | | East, North, South, West, Online | never missing |
| store_type | Format | text | | Flagship, Standard, Outlet, Online | never missing |
| opened_date | Opening date | date (YYYY-MM-DD) | | | never missing |
| square_feet | Selling floor area | integer | square feet | > 0 | the website has no floor area |
| distribution_center | DC that replenishes the store | text | | DC-EAST, DC-WEST | the website is supplied by drop-ship |

### products.csv

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| product_id | Product identifier | text | | P001–P060 | never missing |
| product_name | Product name | text | | | never missing |
| category | Merchandise category | text | | Kitchen, Bedding & Bath, Small Appliances, Home Decor, Storage | never missing |
| list_price | Price per unit before discounts and tax | decimal | USD | > 0 | never missing |
| unit_cost | Standard cost per unit | decimal | USD | > 0 | cost not loaded (P058 only) |
| supplier_id | Current supplier | text | | SUP01–SUP08 | never missing |
| launch_date | First day on sale, if launched in 2026 | date | | | on sale all year |

### suppliers.csv

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| supplier_id | Supplier identifier | text | | SUP01–SUP08 | never missing |
| supplier_name | Supplier name (fictional) | text | | | never missing |
| supplier_category | Main category supplied | text | | the five categories | never missing |
| location | Where the supplier ships from | text | | | never missing |

### customers.csv

Loyalty members only. The file holds no names, emails, or addresses: no analysis in the
book needs them (data minimization).

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| customer_id | Loyalty member identifier | text | | C00001–C03200 | never missing |
| join_date | Date the member joined | date | | | never missing |
| home_store_id | Store the member chose as home | text | | S01–S08 | an online-only member |
| loyalty_tier | Tier | text | | Bronze, Silver, Gold | never missing |

### sales.csv and sales_export.csv

`sales.csv` holds IDs only. `sales_export.csv` is the reporting team's flat export: the same
lines joined to `products.csv` and `stores.csv`. Chapters 6–8 use the export; Chapter 11
rebuilds it from the separate tables.

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| line_id | Transaction line identifier | text | | L0000001… | never missing |
| transaction_id | Transaction (receipt) identifier; for `WEB`, the order ID | text | | T…, W… | never missing |
| transaction_date | Date of sale | date | | 2026-01-01 to 2026-12-10 | never missing |
| store_id | Where the sale happened | text | | S01–S08, WEB | never missing |
| store_region | Region of the store (export only) | text | | East, North, South, West, Online | never missing |
| channel | Store or Online (export only) | text | | Store, Online | never missing |
| product_id | Product sold | text | | P001–P060 | never missing |
| product_name | Product name (export only) | text | | | never missing |
| category | Product category (export only) | text | | the five categories | never missing |
| quantity | Units on the line | integer | units | ≥ 1 | never missing |
| unit_price | List price per unit | decimal | USD | > 0 | never missing |
| discount_amount | Total discount on the line (not per unit) | decimal | USD | 0 to quantity × unit_price | never missing; 0 = no discount |
| unit_cost | Standard cost per unit (export only) | decimal | USD | > 0 | cost not loaded (P058) |
| returned | Whether the whole line was later returned | Boolean | | True, False | never missing |
| customer_id | Loyalty member, if the shopper gave one | text | | C… | **not a loyalty member** (store) or **guest checkout** (online): not an error |

### orders.csv

Online orders only, including cancelled ones.

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| order_id | Order identifier (= `transaction_id` of its sales lines) | text | | W… | never missing |
| order_date | Date the order was placed | date | | | never missing |
| customer_id | Loyalty member | text | | C… | guest checkout |
| customer_segment | Guest, New (first online order by a member who joined in 2026), or Returning | text | | Guest, New, Returning | never missing |
| service_level | Shipping service chosen | text | | Standard (promised in 6 days), Priority (3 days) | never missing |
| order_status | Status on December 10, 2026 | text | | Delivered, Shipped, Cancelled | never missing |

A **cancelled** order was cancelled before shipping and never charged: it has no sales
lines and no shipments.

### shipments.csv

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| shipment_id | Shipment identifier | text | | SH… | never missing |
| order_id | Order shipped | text | | W… | never missing |
| supplier_id | Supplier that shipped it (drop-ship) | text | | SUP01–SUP08 | never missing |
| ship_date | Date shipped | date | | | never missing |
| promised_date | Delivery date promised at checkout | date | | | never missing |
| delivered_date | Date delivered | date | | | **still in transit** on December 10: not late, not on time |
| shipping_cost | Cost to HarborPoint | decimal | USD | > 0 | never missing |

### campaigns.csv

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| campaign_id | Campaign identifier | text | | CMP01–CMP10 | never missing |
| campaign_name | Campaign name | text | | | never missing |
| channel | Advertising channel | text | | Search, Social, Email, Display, Affiliate | never missing |
| week_start | Monday that starts the week | date | | | never missing |
| impressions | Times an ad was shown; **for Email, emails delivered** | integer | count | ≥ 0 | never missing |
| clicks | Clicks on the ad or email | integer | count | ≥ 0 | never missing |
| conversions | Online orders the platform attributes to the campaign | integer | count | ≥ 0 | never missing |
| spend | Advertising cost for the week | decimal | USD | ≥ 0 | never missing |
| attributed_revenue | Net sales of the attributed orders, as reported by the platform | decimal | USD | ≥ 0 | never missing |

A week with no row means the campaign did not run that week. Each platform attributes
orders by its own rules, and an order can be credited by more than one platform: **summed
conversions overstate the number of orders**.

"Email - Loyalty Monthly" (CMP05) goes to HarborPoint's whole mailing list, about 45,000
addresses, not only to the loyalty members in `customers.csv`. One batch goes out each
week, so each address gets the email about once a month. The list itself is not in the
data.

### inventory.csv

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| product_id | Product | text | | P001–P060 | never missing |
| location_id | Distribution center | text | | DC-EAST, DC-WEST | never missing |
| snapshot_date | Monday the count was taken | date | | | never missing |
| on_hand_units | Units on hand at the snapshot | integer | units | ≥ 0; 0 = stockout | never missing |

### finance.csv

The monthly management report. Revenue for Stores and E-commerce equals the month's net
sales from the transaction files (rounded to $0.1 thousand). December 2026 is not closed
and is not in the file.

| Column | Description | Type | Units | Allowed values | Missing means |
| :--- | :--- | :--- | :--- | :--- | :--- |
| period | Calendar month | text (YYYY-MM) | | 2025-02 to 2026-11 | never missing |
| fiscal_year | Fiscal year | text | | FY2025, FY2026 | never missing |
| fiscal_quarter | Fiscal quarter | text | | Q1–Q4 | never missing |
| business_unit | Unit | text | | Stores, E-commerce, Marketplace (from 2026-07) | never missing |
| revenue | Net sales | decimal | **USD thousands** | ≥ 0 | never missing |
| expenses | All costs: cost of goods sold, store or platform operations, shipping, marketing | decimal | **USD thousands** | ≥ 0 | never missing |
| budget_revenue | Budgeted net sales | decimal | **USD thousands** | ≥ 0 | never missing |
| budget_expenses | Budgeted expenses | decimal | **USD thousands** | ≥ 0 | never missing |

## Business measures

Organizations define these measures differently. These are HarborPoint's definitions, and
every chapter uses them. State the definition before calculating any measure.

| Measure | Definition | Formula | Units | Denominator | Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Gross sales | Sales at list price | Σ quantity × unit_price | USD | — | before discounts and returns |
| Discounts | Price reductions given | Σ discount_amount | USD | — | |
| Returns | Sales after discount on lines later returned | Σ (quantity × unit_price − discount_amount) for returned lines | USD | — | whole lines only |
| **Net sales** | Revenue kept | gross sales − discounts − returns | USD | — | excludes tax and shipping |
| Units sold | Units kept | Σ quantity for lines not returned | units | — | |
| Cost of goods sold (COGS) | Standard cost of units kept | Σ quantity × unit_cost for lines not returned | USD | — | returned units go back to stock; P058 has no cost |
| Gross profit | | net sales − COGS (lines with a known cost) | USD | — | excludes operating costs |
| Gross margin | Share of net sales kept after COGS | Σ gross profit ÷ Σ net sales, over lines with a known cost | % | net sales | a ratio of sums, never an average of line margins |
| Average transaction value | Net sales per transaction | net sales ÷ distinct transaction_id | USD | transactions | differs from net sales per line |
| Category contribution | A category's share of net sales | category net sales ÷ total net sales | % | total net sales | |
| Click-through rate (CTR) | | clicks ÷ impressions | % | impressions | Email "impressions" are deliveries |
| Conversion rate | | conversions ÷ clicks | % | clicks | platform attribution |
| Cost per click (CPC) | | spend ÷ clicks | USD | clicks | |
| Cost per acquisition (CPA) | | spend ÷ conversions | USD | conversions | attribution overlaps across platforms |
| Return on advertising spend (ROAS) | | attributed revenue ÷ spend | ratio | spend | revenue, not profit; not causal |
| On-time delivery rate (shipment) | | shipments delivered on or before promised_date ÷ shipments delivered | % | delivered shipments | in-transit shipments excluded |
| On-time delivery rate (order) | Order whose every shipment was on time | on-time orders ÷ delivered orders | % | delivered orders | |
| Fulfillment time | | delivered_date − order_date | days | — | uses the order date |
| Stockout rate | Snapshots with nothing on hand | snapshots with on_hand_units = 0 ÷ snapshots taken | % | snapshots taken | a missing snapshot is not a stockout |
| Profit (finance) | | revenue − expenses | USD thousands | — | |
| Profit margin | | profit ÷ revenue | % | revenue | |
| Budget variance | | actual − budget | USD thousands | — | for expenses, positive = over budget |
| Percentage change | | (current − prior) ÷ prior | % | the prior value | compare equivalent periods |
| Percentage-point change | | current rate − prior rate | points | — | for rates and shares |

## Notes from HarborPoint's data team

Wen Zhao, HarborPoint's data platform manager, keeps these notes on the extracts. They
describe what the data team already knows. They are not a complete list of problems: the
raw files came straight from operational systems, so inspect every file before you use it.

1. **December 2026 is a partial month.** The extracts end on December 10, 2026. Do not
   compare December with a complete month.
2. **Store calendar.** Canyon Gate (`S08`) opened on August 15, 2026. All physical stores
   were closed on Thanksgiving (November 26, 2026). Bayview (`S05`) and Palm Court (`S06`)
   were closed on September 29–30, 2026, because of a storm. A closed store has no sales
   that day: that is a true absence of sales, not missing data.
3. **Category history.** Until 2026 the category Bedding & Bath was called "Bed & Bath." The
   rename reached the stores' systems at different times.
4. **Product cost.** Merchandising has not yet entered a standard cost for the Modular Cube
   Shelf (`P058`), launched October 5, 2026.
5. **Finance correction.** After the monthly extract was produced, Finance sent one
   corrected record as `raw/finance_correction_2026-10.csv`. Finance says the extract is
   otherwise final.
6. **Marketplace.** Marketplace sales are settled by the marketplace operator and appear
   only in the finance report.

## Files in `raw/`

`raw/` holds the extracts exactly as the operational systems delivered them:
`sales_export_raw.csv`, `products_raw.csv`, `customers_raw.csv`, `shipments_raw.csv`,
`campaigns_raw.csv`, `inventory_raw.csv`, `finance_raw.csv`, and
`finance_correction_2026-10.csv`. They follow the column definitions above but have not
been checked against them. Treat every rule in this dictionary as something to verify, not
something to assume.

## Small teaching files (`small/`)

| File | Rows | Used in | Purpose |
| :--- | :--- | :--- | :--- |
| sales_sample.csv | 14 lines, 5 transactions | Ch 6 | lines versus transactions, checked by hand |
| store_daily_revenue.csv | 42 | Ch 7 | blank totals: storm closures (true zero) and failed uploads (unknown) look alike |
| store_calendar.csv | 42 | Ch 7 | which blank is which |
| supplier_on_time_example.csv | 4 | Ch 12 | the Simpson's paradox teaching table |
| join_sales.csv, join_products.csv | 4, 4 | Ch 11 | row multiplication and unmatched keys by hand |
