# Data notes

**From:** Wen Zhao, Data Platform Manager, HarborPoint Retail Group (fictional)
**About:** the six files in `data/`

These are the facts my team and operations have confirmed about the extracts. They are
business facts, not instructions: deciding what they mean for the analysis is your job.

**Period.** The extracts cover orders placed from January 1 to December 10, 2026. They
were run on December 11, 2026. Statuses and delivery dates are as of December 10.

**Orders and lines.** `orders.csv` has one row per online order, cancelled orders
included. A cancelled order was cancelled before shipping: it has no lines and no
shipments. `order_lines.csv` has one row per line of an order that was not cancelled;
its `transaction_id` is the order's `order_id`. A returned line was shipped and later
returned.

**Shipments.** Online orders are drop-shipped: each supplier whose products are in an
order sends one shipment for that order. A shipment with no delivery date was still in
transit on December 10. Until a carrier scans a package, the platform shows the
supplier's planned ship date as the ship date. `shipping_cost` is what HarborPoint pays
for the shipment.

**Promises.** Standard shipping promises delivery within six days of the order date;
Priority within three. The customer chooses the service level at checkout, and the
checkout page has always shown the customer a delivery date by that rule. The order
system writes `promised_date` into the shipment record afterward. The order system's
date service was replaced during the week of October 12.

**Supplier portals.** Each supplier enters its shipments in a supplier portal.
Northfield Textiles moved to a new portal in March.

**Products.** Every product has exactly one current supplier. When a product moves to a
new supplier, merchandising adds a row for the new supplier and is supposed to retire
the old one.

**Inventory.** The distribution centers, DC-EAST and DC-WEST, replenish the stores;
online orders do not come from them. Each center counts every product's units on hand
each Monday, and a count of zero is a stockout. Products launched in October are
counted from their launch week. DC-EAST's warehouse system was upgraded in June.

**What the data do not contain.** Carriers, routes, or tracking events; picking errors,
labor hours, or warehouse costs; customer demand at the distribution centers; the
reasons customers chose a service level; and any experiment.
