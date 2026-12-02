"""Clean raw order data and create analytics-ready metrics."""
from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "orders_raw.csv"
CLEAN_PATH = ROOT / "data" / "processed" / "orders_cleaned.csv"

COST_RATES = {
    "Electronics": .72,
    "Home & Kitchen": .61,
    "Fashion": .48,
    "Beauty": .43,
    "Sports": .55,
}


def clean_orders(source: pd.DataFrame) -> pd.DataFrame:
    df = source.copy()
    df.columns = df.columns.str.strip().str.lower()
    required = {"order_id", "order_date", "quantity", "unit_price", "discount_pct", "delivery_status", "category"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    df["order_id"] = df["order_id"].astype("string").str.strip()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ["quantity", "unit_price", "discount_pct", "shipping_days", "product_rating"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df["delivery_status"] = df["delivery_status"].astype("string").str.strip().str.title()
    df["category"] = df["category"].astype("string").str.strip()
    df = df.dropna(subset=["order_id", "order_date", "quantity", "unit_price", "discount_pct"])
    df = df[(df["quantity"] > 0) & (df["unit_price"] > 0)]
    df = df.drop_duplicates(subset=["order_id"], keep="first").copy()

    text_columns = ["customer_id", "customer_segment", "city", "state", "sales_channel", "sub_category", "product", "payment_method"]
    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()
            df[col] = df[col].fillna("Unknown").replace("", "Unknown")

    df["discount_pct"] = df["discount_pct"].clip(0, .80)
    df["shipping_days"] = df["shipping_days"].fillna(df["shipping_days"].median()).clip(lower=0)
    df["product_rating"] = df["product_rating"].clip(1, 5)

    df["gross_sales"] = (df["quantity"] * df["unit_price"]).round(2)
    df["discount_amount"] = (df["gross_sales"] * df["discount_pct"]).round(2)
    eligible = ~df["delivery_status"].isin(["Cancelled", "Returned"])
    df["net_sales"] = ((df["gross_sales"] - df["discount_amount"]) * eligible.astype(int)).round(2)
    df["cost_rate"] = df["category"].map(COST_RATES).fillna(.60)
    df["cost_of_goods"] = (df["net_sales"] * df["cost_rate"]).round(2)
    df["profit"] = (df["net_sales"] - df["cost_of_goods"]).round(2)
    df["profit_margin"] = df["profit"].div(df["net_sales"]).where(df["net_sales"].ne(0), 0).round(4)
    df["on_time_delivery"] = (df["delivery_status"].eq("Delivered") & df["shipping_days"].le(5))
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["order_year"] = df["order_date"].dt.year.astype(int)

    ordered_columns = [
        "order_id", "order_date", "order_month", "order_year", "customer_id", "customer_segment",
        "city", "state", "sales_channel", "category", "sub_category", "product", "quantity",
        "unit_price", "discount_pct", "gross_sales", "discount_amount", "net_sales", "cost_rate",
        "cost_of_goods", "profit", "profit_margin", "payment_method", "shipping_days",
        "delivery_status", "on_time_delivery", "product_rating",
    ]
    return df[ordered_columns].sort_values("order_date").reset_index(drop=True)


def main() -> None:
    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Raw data not found: {RAW_PATH}. Run scripts/generate_data.py first.")
    raw = pd.read_csv(RAW_PATH)
    cleaned = clean_orders(raw)
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=False, date_format="%Y-%m-%d")
    print(f"Raw rows: {len(raw):,}")
    print(f"Clean rows: {len(cleaned):,}")
    print(f"Rows removed: {len(raw) - len(cleaned):,}")
    print(f"Cleaned data saved to: {CLEAN_PATH}")


if __name__ == "__main__":
    main()
