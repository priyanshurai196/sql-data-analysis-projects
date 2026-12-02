# E-commerce Sales & Operations Analytics

![E-commerce Sales & Operations Dashboard Preview](assets/dashboard_preview.svg)

*Interactive dashboard source: [app.py](app.py). The image below is a static preview; run the app for filters and interactivity.*

An end-to-end Data Analyst portfolio project covering synthetic data generation, data cleaning, SQL business analysis, an interactive Streamlit dashboard, and a Power BI-ready model.

> **Dataset notice:** All orders, customers, revenue, costs, ratings and operational measures are generated synthetic data. They do not describe a real retailer.

## What this project demonstrates

- Reproducible synthetic order data with 3,200 generated orders and intentional data-quality issues.
- Python ETL for validation, deduplication, missing-value handling and derived business metrics.
- Interactive dashboard with date, state, category, sales channel and delivery-status filters.
- SQL scripts for KPI reporting, trends, profitability, geography, customer segments, discounts and fulfilment.
- Power BI DAX measures, Calendar table guidance and suggested report pages.
- pytest coverage for key data-cleaning and metric rules.

## Business questions

1. How do revenue, profit and order volume trend over time?
2. Which categories, products, cities and channels contribute most to revenue and profit?
3. How do discount levels relate to net revenue and profitability?
4. What share of orders are delivered, returned or cancelled?
5. What is the on-time delivery rate under the project's five-day assumption?
6. Which customer segments contribute most to revenue?

## Technology

Python · Pandas · NumPy · SQL (SQLite-compatible) · Streamlit · Plotly · Power BI · DAX · pytest

## Project structure

~~~text
E-commerce-Sales-Operations-Analytics/
├── app.py
├── requirements.txt
├── scripts/
│   ├── generate_data.py
│   └── etl.py
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
├── powerbi/
│   ├── measures.dax
│   └── model_guide.md
├── tests/
│   └── test_etl.py
└── docs/
    ├── data_dictionary.md
    └── insights.md
~~~

The raw and processed CSVs are generated locally by the scripts and intentionally are not committed to keep the repository lightweight.

## Run locally

### 1. Clone and install

~~~bash
git clone https://github.com/priyanshurai196/sql-data-analysis-projects.git
cd sql-data-analysis-projects/E-commerce-Sales-Operations-Analytics
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
~~~

### 2. Generate and clean the sample data

~~~bash
python scripts/generate_data.py
python scripts/etl.py
~~~

### 3. Launch the interactive dashboard

~~~bash
streamlit run app.py
~~~

The dashboard also creates the data automatically on first run if the processed CSV is missing.

### 4. Run tests

~~~bash
pytest -q
~~~

## SQL workflow

Load data/processed/orders_cleaned.csv into a table named orders_cleaned using your preferred SQL client. Run sql/schema.sql to review the expected SQLite-compatible schema and indexes, then execute sql/analysis_queries.sql.

Quick SQLite load:

~~~python
import sqlite3
import pandas as pd

orders = pd.read_csv("data/processed/orders_cleaned.csv")
with sqlite3.connect("ecommerce_analytics.db") as con:
    orders.to_sql("orders_cleaned", con, if_exists="replace", index=False)
~~~

## Power BI workflow

Import data/processed/orders_cleaned.csv, create the Calendar table and relationship described in powerbi/model_guide.md, then add measures from powerbi/measures.dax. The DAX source and modelling instructions are included; a native .pbix file is not included.

## KPI definitions and assumptions

| KPI | Definition |
|---|---|
| Gross Sales | Quantity × Unit Price before discounts |
| Discount Amount | Gross Sales × Discount % |
| Net Revenue | Gross Sales less discount; zero for Cancelled and Returned orders |
| Profit | Net Revenue less estimated cost of goods |
| Profit Margin | Profit ÷ Net Revenue |
| Average Order Value | Net Revenue ÷ distinct orders in the filtered view |
| Return Rate | Returned orders ÷ distinct orders |
| Cancellation Rate | Cancelled orders ÷ distinct orders |
| On-time Delivery | Delivered orders shipped within five days ÷ delivered orders |

Category cost rates are illustrative assumptions defined in scripts/etl.py. Revenue and profit are set to zero for cancelled and returned orders in this simplified model. These are project-specific rules, not industry standards.

## Illustrative generated sample

With the default seed and current generator logic, the ETL produces 3,187 valid unique orders from 3,218 raw rows. The generated sample contains approximately ₹5.98 crore net revenue, ₹2.01 crore estimated profit and a 33.6% estimated profit margin. Around 73.9% of delivered orders meet the project's five-day on-time rule. These figures are synthetic and can change if the generator logic or seed is changed.

See docs/insights.md for further interpretation and limitations.

## Limitations

- Synthetic data; it is not suitable for claims about real business performance.
- Category cost rates are fixed assumptions, not observed procurement costs.
- The five-day delivery SLA is a demonstration rule.
- The data is at one row per order and does not model multi-line baskets or partial returns.
- Marketing spend, payment fees, shipping costs and inventory availability are not modelled, so contribution profit and causal conclusions cannot be calculated.

Built as a Data Analyst portfolio project by Priyanshu Rai.
