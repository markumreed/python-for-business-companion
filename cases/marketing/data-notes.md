# Data notes

**From:** Wen Zhao, Data Platform Manager, HarborPoint Retail Group (fictional)
**About:** `data/campaigns_case_raw.csv` and `data/orders.csv`

These are the facts my team and finance have confirmed about the extract. They are
business facts, not instructions: deciding what they mean for the analysis is your job.

**The campaign extract.** One row is one campaign in one week: its channel, the
platform's impressions, clicks, attributed conversions, spend in US dollars, and
attributed revenue. Weeks start on Monday, from January 5 to November 30, 2026; the
last week ends on December 6. Columns and measures are those in
`datasets/data-dictionary.md`. The file is exactly what the five platforms exported and
my team combined. Nothing in it has been corrected.

**Weeks without a row.** A campaign has a row only for weeks in which it ran. A week
with no row is a week the campaign did not run, not a week of zero results.

**Conversions and revenue.** These are each platform's own figures, credited by its own
rules. The platforms do not share data, and an order can be credited by more than one
of them.

**The affiliate network.** HarborPoint renegotiated its contract with the affiliate
network in September. The network ran no promotions while the new terms were agreed.

**Search.** The search platform's export connection timed out during the week of
November 16 and was rerun.

**Email.** The win-back campaign (CMP06) was moved to the email platform's new
reporting export at the start of October. The loyalty email (CMP05) stays on the old
export until January. It goes to our whole mailing list, about 45,000 addresses, and not
only to loyalty members. One batch goes out each week, so each address gets it about
once a month.

**Display.** The display platform had a reporting outage in August. Its reports for
that month were rebuilt by its support team from the platform's logs.

**Social.** The holiday social campaign (CMP09) was set up in November by a different
member of the team from the one who set up the spring and summer campaigns.

**Orders.** `orders.csv` has one row per online order placed on HarborPoint.com, with
its date, service level, status, and customer segment (Guest, New, or Returning). A New
order is the first online order of a loyalty member who joined in 2026. Cancelled
orders are included, with status Cancelled. The file runs from January 1 to
December 10, 2026. It does not say which campaign, if any, led to an order.

**Online margin and sales (from finance).** The website's gross margin for 2026, on kept
lines with a known cost, is 48.56 percent. The website's net sales from January 5 to
December 6, 2026, the weeks the campaign extract covers, were $666,596.30.

**Stores.** Canyon Gate (`S08`) opened on August 15, 2026, with a loyalty sign-up event
on its opening day.

**What the data do not contain.** Reach (the number of distinct people who saw an ad),
any record of which customers saw which ads, and any experiment or holdout group.
