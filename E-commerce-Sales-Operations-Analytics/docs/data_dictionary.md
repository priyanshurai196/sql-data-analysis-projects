# Data Dictionary

The processed file is data/processed/orders_cleaned.csv. One row represents one unique order in this simplified synthetic dataset.

| Column | Type | Description |
|---|---|---|
| order_id | Text | Unique order identifier |
| order_date | Date | Date the order was placed |
| order_month | Text | Month key in YYYY-MM format |
| order_year | Integer | Calendar year of the order |
| customer_id | Text | Synthetic customer identifier |
| customer_segment | Text | New, Returning, VIP or Unknown |
| city / state | Text | Shipping city and state |
| sales_channel | Text | Website, Mobile App, Marketplace or Social Commerce |
| category / sub_category | Text | Product classification |
| product | Text | Synthetic product name |
| quantity | Integer | Units purchased |
| unit_price | Decimal | Price per unit in INR |
| discount_pct | Decimal | Discount proportion |
| gross_sales | Decimal | Quantity multiplied by unit price |
| discount_amount | Decimal | Gross sales multiplied by discount proportion |
| net_sales | Decimal | Post-discount revenue; zero for returned/cancelled orders |
| cost_rate | Decimal | Assumed category cost ratio |
| cost_of_goods | Decimal | Net sales multiplied by assumed cost ratio |
| profit | Decimal | Net sales less estimated cost of goods |
| profit_margin | Decimal | Profit divided by net sales; zero when net sales is zero |
| payment_method | Text | Synthetic payment type |
| shipping_days | Decimal | Shipping duration in days |
| delivery_status | Text | Delivered, In Transit, Cancelled or Returned |
| on_time_delivery | Boolean | True for Delivered orders shipped within five days |
| product_rating | Decimal | Synthetic rating on a 1–5 scale |

## Interpretation notes

All records and values are synthetic. cost_rate is a fixed modelling assumption by product category, not actual supplier cost. The delivery threshold is five days for demonstration. The dataset is single-order-grain and does not model multiple line items per order.
