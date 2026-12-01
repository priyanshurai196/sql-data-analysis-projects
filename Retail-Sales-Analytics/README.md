# Retail Sales Analytics — Business Performance Analysis

![Retail Sales Analytics dashboard preview](./dashboard_preview.svg)

> **Dashboard note:** This is a static Python/Matplotlib preview generated from the synthetic dataset, not a Power BI `.pbix` report.

A portfolio project demonstrating an end-to-end retail sales analysis workflow with **Excel, SQL, Python and Power BI**.

## Project Overview
This project analyses 5,000 synthetic retail transactions to understand sales performance, profitability, regional and category performance, product contribution, discount patterns, payment methods and monthly trends.

## Generate the Dataset
The full data is reproducible from the included generator:

```bash
python generate_dataset.py
```

This creates `retail_sales_dataset.csv` with 5,000 synthetic transactions spanning 2024–2025. All records and profit values are simulated for portfolio/learning purposes.

## Business Objectives
- Monitor total sales, profit, orders, units sold and profit margin.
- Identify high-performing regions, cities and product categories.
- Track monthly sales and profit trends.
- Understand discount and payment-method patterns.
- Translate findings into practical commercial recommendations.

## Dataset Fields
Order_ID, Order_Date, Customer_ID, Region, City, Category, Product, Quantity, Unit_Price, Discount, Sales, Profit, Payment_Method.

## Tools
- **Excel:** KPI calculations, data checks and exploratory analysis.
- **SQL (PostgreSQL):** aggregations, CTEs, ranking and month-over-month analysis.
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
```bash
pip install -r requirements.txt
python generate_dataset.py
python analysis.py
```

## SQL
Run `analysis_queries.sql` after loading the generated CSV into a PostgreSQL table named `retail_sales`.

## Workflow
1. Generate and validate the synthetic data.
2. Explore KPIs and segment performance in Excel/Python.
3. Run the SQL business questions.
4. Build the interactive Power BI dashboard.
5. Summarize insights and recommendations.

## Important Note
All transaction data is **synthetic** and generated for portfolio/learning purposes. Profit values are simulated and must not be interpreted as actual company financial results.

## Project Structure
```text
Retail-Sales-Analytics/
├── README.md
├── generate_dataset.py
├── retail_sales_dataset.csv       # generated locally
├── sales_analysis_starter.xlsx    # starter workbook in the downloadable project ZIP
├── analysis_queries.sql
├── analysis.py
├── requirements.txt
├── data_dictionary.md
└── business_questions.md
```
