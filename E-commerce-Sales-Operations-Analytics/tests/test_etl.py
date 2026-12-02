import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from etl import clean_orders  # noqa: E402


def sample_data() -> pd.DataFrame:
    return pd.DataFrame([
        {"order_id": "A1", "order_date": "2025-01-01", "customer_id": "C1", "customer_segment": "New",
         "city": "Bengaluru", "state": "Karnataka", "sales_channel": "Website", "category": "Electronics",
         "sub_category": "Audio", "product": "Earbuds", "quantity": 2, "unit_price": 1000,
         "discount_pct": .10, "payment_method": "UPI", "shipping_days": 3,
         "delivery_status": "Delivered", "product_rating": 5},
        {"order_id": "A1", "order_date": "2025-01-01", "customer_id": "C1", "customer_segment": "New",
         "city": "Bengaluru", "state": "Karnataka", "sales_channel": "Website", "category": "Electronics",
         "sub_category": "Audio", "product": "Earbuds", "quantity": 2, "unit_price": 1000,
         "discount_pct": .10, "payment_method": "UPI", "shipping_days": 3,
         "delivery_status": "Delivered", "product_rating": 5},
        {"order_id": "A2", "order_date": "2025-01-03", "customer_id": "C2", "customer_segment": None,
         "city": None, "state": "Delhi", "sales_channel": "Mobile App", "category": "Fashion",
         "sub_category": "Footwear", "product": "Shoes", "quantity": 1, "unit_price": 2000,
         "discount_pct": .20, "payment_method": None, "shipping_days": 7,
         "delivery_status": "Returned", "product_rating": 4},
        {"order_id": "A3", "order_date": "2025-01-04", "customer_id": "C3", "customer_segment": "New",
         "city": "Pune", "state": "Maharashtra", "sales_channel": "Website", "category": "Beauty",
         "sub_category": "Skincare", "product": "Serum", "quantity": 0, "unit_price": 500,
         "discount_pct": 0, "payment_method": "Card", "shipping_days": 2,
         "delivery_status": "Delivered", "product_rating": 3},
    ])


def test_deduplicates_and_drops_invalid_quantity():
    result = clean_orders(sample_data())
    assert result["order_id"].tolist() == ["A1", "A2"]


def test_calculates_revenue_and_profit():
    result = clean_orders(sample_data()).set_index("order_id")
    assert result.loc["A1", "gross_sales"] == 2000
    assert result.loc["A1", "discount_amount"] == 200
    assert result.loc["A1", "net_sales"] == 1800
    assert result.loc["A1", "profit"] > 0


def test_returned_order_has_zero_net_revenue_and_unknowns_are_filled():
    result = clean_orders(sample_data()).set_index("order_id")
    assert result.loc["A2", "net_sales"] == 0
    assert result.loc["A2", "city"] == "Unknown"
    assert result.loc["A2", "payment_method"] == "Unknown"


def test_on_time_delivery_rule():
    result = clean_orders(sample_data()).set_index("order_id")
    assert bool(result.loc["A1", "on_time_delivery"]) is True
    assert bool(result.loc["A2", "on_time_delivery"]) is False
