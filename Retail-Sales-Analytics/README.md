# Retail Sales Analytics — Business Performance Analysis

A portfolio project demonstrating an end-to-end retail sales analysis workflow with **Excel, SQL, Python and Power BI**.

## Project Overview
This project analyses 5,000 synthetic retail transactions to understand sales performance, profitability, regional and category performance, product contribution, discount patterns, payment methods and monthly trends.

## Business Objectives
- Monitor total sales, profit, orders, units sold and profit margin.
- Identify high-performing regions, cities and product categories.
- Track monthly sales and profit trends.
- Understand discount and payment-method patterns.
- Translate findings into practical commercial recommendations.

## Dataset
The dataset contains **5,000 synthetic transactions** covering 2024–2025.

- `retail_sales_dataset.csv.gz` — compressed CSV dataset (extract it to obtain `retail_sales_dataset.csv`).
- `sales_analysis_starter.xlsx` — Excel starter workbook with data and KPI formulas.
- `data_dictionary.md` — column definitions.
- `business_questions.md` — analysis questions to investigate.

### Fields
Order_ID, Order_Date, Customer_ID, Region, City, Category, Product, Quantity, Unit_Price, Discount, Sales, Profit, Payment_Method.

## Tools
- **Excel:** KPI calculations, data checks and exploratory analysis.
- **SQL (PostgreSQL):** aggregations, joins/CTEs, ranking and month-over-month analysis.
- **Python:** pandas-based profiling and matplotlib trend visualization.
- **Power BI:** interactive dashboard design and DAX measures.

## Suggested Power BI Dashboard
1. **Executive Overview:** Total Sales, Total Profit, Orders, Units Sold, Profit Margin, monthly trend, sales by region/category.
2. **Product & Category:** Top products, category sales vs. profit, quantity sold.
3. **Regional Analysis:** Region and city ranking, sales and profit comparisons.
4. **Discount & Customer:** Discount bands, payment mix and leading customers.

## Recommended DAX Measures
```DAX
Total Sales = SUM(retail_sales[Sales])
Total Profit = SUM(retail_sales[Profit])
Total Orders = DISTINCTCOUNT(retail_sales[Order_ID])
Units Sold = SUM(retail_sales[Quantity])
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)
Total Customers = DISTINCTCOUNT(retail_sales[Customer_ID])
```

## Run the Python Analysis
Extract `retail_sales_dataset.csv.gz` into this folder, then run:

```bash
pip install -r requirements.txt
python analysis.py
```

## SQL
Run `analysis_queries.sql` after loading the extracted CSV into a table named `retail_sales` in PostgreSQL.

## Workflow
1. Validate the source data and check missing values.
2. Explore KPIs and segment performance in Excel/Python.
3. Run the SQL business questions.
4. Build the interactive Power BI dashboard.
5. Summarize insights and recommendations.

## Important Note
All transaction data is **synthetic** and intended for portfolio/learning purposes. Profit values are simulated and must not be interpreted as actual company financial results.

## Project Structure
```text
Retail-Sales-Analytics/
├── README.md
├── retail_sales_dataset.csv.gz
├── sales_analysis_starter.xlsx
├── analysis_queries.sql
├── analysis.py
├── requirements.txt
├── data_dictionary.md
└── business_questions.md
```
