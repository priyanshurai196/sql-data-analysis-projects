# Sample Business Insights

> These observations are calculated from the deterministic synthetic dataset generated with seed 42. They are demonstration findings, not claims about a real retailer.

## Executive snapshot

The current generated sample has 3,187 valid unique orders after the ETL step removed duplicate and invalid rows. Net revenue is approximately ₹5.98 crore and estimated profit is ₹2.01 crore, for an estimated profit margin of 33.6%. Revenue and profit exclude cancelled and returned orders under the simplified project definition.

## Category performance

Electronics is the largest revenue category in this sample, generating approximately ₹3.95 crore and representing around two-thirds of net revenue. Home & Kitchen is second at approximately ₹98.4 lakh. Beauty contributes the least revenue, at approximately ₹16.3 lakh.

**Business question to explore:** Is Electronics concentration creating category risk? Compare category-level profit margin and the share of total revenue before deciding where to invest in assortment expansion.

## Geography and channels

Maharashtra has the highest revenue of the represented states, at approximately ₹89.1 lakh. Website and Mobile App are the two largest channels by revenue, each contributing roughly ₹2 crore.

**Business question to explore:** Compare acquisition cost and fulfilment cost by channel before shifting marketing budget. Revenue alone does not indicate channel profitability after marketing expense.

## Fulfilment

Approximately 76.1% of orders are Delivered, 13.2% are In Transit, 6.4% are Cancelled and 4.3% are Returned. Among delivered orders, around 73.9% meet the project's on-time rule of shipping within five days.

**Business question to explore:** Segment late deliveries by city, category and sales channel to identify where fulfilment improvements could have the highest impact.

## Important limitations

- Data is synthetic and designed for portfolio demonstration.
- Category cost rates are fixed assumptions rather than observed procurement costs.
- Shipping time is generated, and on-time delivery uses a simple five-day cutoff.
- The data model is at one row per order; it does not represent multi-line baskets or partial returns.
- The dataset does not include marketing spend, payment fees, shipping costs or inventory availability, so contribution profit and causal conclusions cannot be calculated.
