# Power BI Model & Report Guide

## Load the data

Import data/processed/orders_cleaned.csv into Power BI Desktop and rename the table to orders_cleaned.

## Date dimension

Create a calendar table and mark it as the Date table:

~~~dax
Calendar =
ADDCOLUMNS(
    CALENDAR(MIN(orders_cleaned[order_date]), MAX(orders_cleaned[order_date])),
    "Year", YEAR([Date]),
    "Month Number", MONTH([Date]),
    "Month", FORMAT([Date], "MMM"),
    "Year Month", FORMAT([Date], "YYYY-MM"),
    "Quarter", "Q" & FORMAT([Date], "Q")
)
~~~

Sort Calendar[Month] by Calendar[Month Number]. Create a one-to-many, single-direction relationship from Calendar[Date] to orders_cleaned[order_date].

## Recommended report pages

1. **Executive Overview:** Net Revenue, Total Orders, Total Profit, Profit Margin %, Average Order Value, revenue trend and category contribution.
2. **Product & Customer:** Category/sub-category matrix, top products, customer segment and channel performance.
3. **Geographic Performance:** Revenue and profit by State and City; include drill-down from State to City.
4. **Fulfilment & Returns:** Delivered, returned and cancelled orders, On-Time Delivery %, Average Shipping Days and delivery-status trend.

## Slicers

Use Calendar[Year], Calendar[Month], State, Category, Sales Channel, Customer Segment and Delivery Status. Keep slicers synced across report pages.

## Measure definitions

All measures are provided in measures.dax. Revenue excludes cancelled and returned orders; gross sales remains the pre-discount merchandise value. On-time delivery is defined as delivered within five shipping days. These rules are project assumptions, not external business standards.
