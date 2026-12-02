"""Generate a reproducible synthetic e-commerce orders dataset."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "orders_raw.csv"


def main() -> None:
    rng = np.random.default_rng(42)
    n = 3200

    city_state = [
        ("Bengaluru", "Karnataka"), ("Mumbai", "Maharashtra"),
        ("Pune", "Maharashtra"), ("Hyderabad", "Telangana"),
        ("Chennai", "Tamil Nadu"), ("Delhi", "Delhi"),
        ("Noida", "Uttar Pradesh"), ("Kolkata", "West Bengal"),
        ("Jaipur", "Rajasthan"), ("Ahmedabad", "Gujarat"),
        ("Kochi", "Kerala"), ("Indore", "Madhya Pradesh"),
    ]
    categories = {
        "Electronics": ["Mobiles", "Laptops", "Accessories", "Audio"],
        "Home & Kitchen": ["Cookware", "Furniture", "Appliances", "Decor"],
        "Fashion": ["Men's Wear", "Women's Wear", "Footwear", "Bags"],
        "Beauty": ["Skincare", "Haircare", "Makeup", "Personal Care"],
        "Sports": ["Fitness", "Outdoor", "Sportswear", "Equipment"],
    }
    products = {
        "Electronics": ["Wireless Earbuds", "Smartphone", "Laptop Stand", "Bluetooth Speaker", "Power Bank"],
        "Home & Kitchen": ["Air Fryer", "Storage Set", "Office Chair", "Mixer Grinder", "Table Lamp"],
        "Fashion": ["Running Shoes", "Cotton Shirt", "Handbag", "Denim Jacket", "Casual Dress"],
        "Beauty": ["Daily Moisturizer", "Vitamin C Serum", "Hair Dryer", "Face Cleanser", "Lipstick Set"],
        "Sports": ["Yoga Mat", "Dumbbell Set", "Cycling Helmet", "Resistance Bands", "Cricket Kit"],
    }
    category_weights = [0.29, 0.22, 0.23, 0.14, 0.12]
    category_names = list(categories)
    chosen_categories = rng.choice(category_names, size=n, p=category_weights)
    dates = pd.Timestamp("2024-01-01") + pd.to_timedelta(rng.integers(0, 730, size=n), unit="D")
    city_indices = rng.integers(0, len(city_state), size=n)
    cities = [city_state[i][0] for i in city_indices]
    states = [city_state[i][1] for i in city_indices]

    price_ranges = {
        "Electronics": (700, 52000), "Home & Kitchen": (250, 18000),
        "Fashion": (350, 8500), "Beauty": (150, 4500), "Sports": (300, 14000),
    }
    unit_prices = np.array([rng.uniform(*price_ranges[c]) for c in chosen_categories]).round(2)
    quantities = rng.choice([1, 2, 3, 4, 5], size=n, p=[0.47, 0.28, 0.14, 0.07, 0.04])
    discounts = np.round(rng.choice([0, .05, .10, .15, .20, .25], size=n, p=[.18, .18, .26, .20, .13, .05]), 2)
    shipping_days = rng.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], size=n, p=[.06, .12, .19, .20, .17, .10, .07, .05, .025, .015])
    status = rng.choice(["Delivered", "In Transit", "Cancelled", "Returned"], size=n, p=[.78, .12, .06, .04])
    customer_ids = [f"C{v:05d}" for v in rng.integers(1, 1150, size=n)]
    customer_segments = rng.choice(["New", "Returning", "VIP"], size=n, p=[.30, .57, .13])
    channels = rng.choice(["Website", "Mobile App", "Marketplace", "Social Commerce"], size=n, p=[.34, .36, .23, .07])
    payment = rng.choice(["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery", "Wallet"], size=n, p=[.34, .24, .14, .09, .13, .06])
    category_subcats = [rng.choice(categories[c]) for c in chosen_categories]
    product_names = [rng.choice(products[c]) for c in chosen_categories]
    ratings = rng.choice([1, 2, 3, 4, 5], size=n, p=[.04, .07, .18, .36, .35]).astype(float)

    df = pd.DataFrame({
        "order_id": [f"ORD{100001+i}" for i in range(n)],
        "order_date": dates.strftime("%Y-%m-%d"),
        "customer_id": customer_ids,
        "customer_segment": customer_segments,
        "city": cities,
        "state": states,
        "sales_channel": channels,
        "category": chosen_categories,
        "sub_category": category_subcats,
        "product": product_names,
        "quantity": quantities,
        "unit_price": unit_prices,
        "discount_pct": discounts,
        "payment_method": payment,
        "shipping_days": shipping_days,
        "delivery_status": status,
        "product_rating": ratings,
    })

    for col, rate in {"city": .012, "customer_segment": .008, "payment_method": .01}.items():
        mask = rng.random(n) < rate
        df.loc[mask, col] = np.nan
    bad_qty_idx = rng.choice(df.index, size=8, replace=False)
    df.loc[bad_qty_idx[:4], "quantity"] = 0
    df.loc[bad_qty_idx[4:], "quantity"] = -1
    bad_price_idx = rng.choice(df.index.difference(bad_qty_idx), size=5, replace=False)
    df.loc[bad_price_idx, "unit_price"] = -99

    duplicates = df.sample(18, random_state=42)
    df = pd.concat([df, duplicates], ignore_index=True)
    RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RAW_PATH, index=False)
    print(f"Created {len(df):,} raw rows at {RAW_PATH}")


if __name__ == "__main__":
    main()
