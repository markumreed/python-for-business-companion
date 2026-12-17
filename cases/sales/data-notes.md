# Data notes

**From:** Wen Zhao, Data Platform Manager, HarborPoint Retail Group (fictional)
**About:** `data/sales_export_case_raw.csv` and `data/stores.csv`

These are the facts my team has confirmed about the extract. They are business facts,
not instructions: deciding what they mean for the analysis is your job.

**The extract.** One row is one sales line: one product on one receipt (a transaction),
with its quantity, list price, discount, standard cost, and whether the line was later
returned. Transactions run from January 1 to December 10, 2026; December is partial.
Columns are those in `datasets/data-dictionary.md`. The file is exactly what the point
of sale and the website sent us. Nothing in it has been corrected.

**Uploads.** When a store's nightly upload fails, the store system resends the whole
day. Occasionally both copies reach us.

**Voids.** A register line that was voided before the receipt closed is sent with
quantity 0 and a `V` at the end of its line number. It was never a sale.

**Category names.** Until January 31, 2026, the category now called Kitchen was named
"Kitchen & Dining." Every register was meant to switch on February 1. Some register
software also sends labels with different capitalization or extra spaces.

**Prices.** List prices did not change during 2026: each product had one list price
all year, in every store and online. Discounts, including the outlet's everyday
discount, are recorded in `discount_amount`, not in `unit_price`.

**Pinecrest Outlet.** The store's registers were replaced over the weekend of May 9 and
10.

**Website.** The price service behind HarborPoint.com had an outage in mid-July. Orders
were taken and charged normally during it.

**Costs.** `unit_cost` is the standard cost for the year. The Modular Cube Shelf
(`P058`) does not have one yet; finance is still setting it.

**Large orders.** Every line in the extract with 50 or more units has been confirmed by
the store as a genuine order.

**Stores.** `stores.csv` gives each store's region, type, opening date, and size.
Canyon Gate (`S08`) opened on August 15, 2026. The website is listed as `WEB`, in the
Online region, with no floor space.

**Customers.** `customer_id` is filled in only when the shopper gave a loyalty
number. A blank means a shopper who is not a loyalty member (in a store) or a guest
checkout (online); it is not an error.
