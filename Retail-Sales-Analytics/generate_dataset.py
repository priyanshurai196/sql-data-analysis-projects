"""Generate the portfolio's 5,000-row synthetic retail dataset.

Run from this directory: python generate_dataset.py
Output: retail_sales_dataset.csv
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
ROW_COUNT = 5000
OUTPUT = Path("retail_sales_dataset.csv")

REGION_CITIES = {
    "North": ["Delhi", "Jaipur", "Chandigarh"],
    "South": ["Bengaluru", "Chennai", "Hyderabad"],
    "East": ["Kolkata", "Bhubaneswar", "Guwahati"],
    "West": ["Mumbai", "Pune", "Ahmedabad"],
    "Central": ["Indore", "Bhopal", "Nagpur"],
}
PRODUCTS = {
    "Electronics": [("Wireless Mouse", 799), ("Keyboard", 1299), ("Headphones", 2499), ("Monitor", 9999)],
    "Furniture": [("Office Chair", 6499), ("Study Desk", 8999), ("Bookshelf", 3999)],
    "Clothing": [("T-Shirt", 699), ("Jeans", 1799), ("Jacket", 3299), ("Sneakers", 2999)],
    "Home & Kitchen": [("Mixer Grinder", 3499), ("Cookware Set", 2199), ("Water Bottle", 499)],
    "Sports": [("Yoga Mat", 899), ("Dumbbells", 1599), ("Cricket Kit", 4999)],
}
PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]
DISCOUNTS = [0, 0.05, 0.10, 0.15, 0.20, 0.25]


def main() -> None:
    rng = random.Random(SEED)
    start = date(2024, 1, 1)
    span_days = 730
    headers = [
        "Order_ID", "Order_Date", "Customer_ID", "Region", "City",
        "Category", "Product", "Quantity", "Unit_Price", "Discount",
        "Sales", "Profit", "Payment_Method",
    ]

    with OUTPUT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        for i in range(ROW_COUNT):
            region = rng.choice(list(REGION_CITIES))
            city = rng.choice(REGION_CITIES[region])
            category = rng.choice(list(PRODUCTS))
            product, base_price = rng.choice(PRODUCTS[category])
            quantity = rng.randint(1, 5)
            unit_price = round(base_price * rng.uniform(0.90, 1.10), 2)
            discount = rng.choices(DISCOUNTS, weights=[18, 18, 25, 18, 14, 7])[0]
            gross = quantity * unit_price
            sales = round(gross * (1 - discount), 2)
            profit = round(sales * rng.uniform(0.08, 0.28), 2)
            order_date = start + timedelta(days=rng.randrange(span_days))
            customer_id = f"C{rng.randint(1, 1200):05d}"
            writer.writerow([
                f"O{i + 100001}", order_date.isoformat(), customer_id, region, city,
                category, product, quantity, f"{unit_price:.2f}", f"{discount:.2f}",
                f"{sales:.2f}", f"{profit:.2f}", rng.choice(PAYMENT_METHODS),
            ])

    print(f"Created {ROW_COUNT:,} synthetic rows: {OUTPUT.resolve()}")


if __name__ == "__main__":
    main()
