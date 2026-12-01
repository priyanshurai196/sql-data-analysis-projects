import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_FILE = Path("retail_sales_dataset.csv")

def main() -> None:
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "Dataset not found. Run 'python generate_dataset.py' first."
        )

    df = pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])
    print("Rows:", len(df))
    print("Missing values:\n", df.isna().sum())

    print("\nKPIs")
    print("Sales:", round(df["Sales"].sum(), 2))
    print("Profit:", round(df["Profit"].sum(), 2))
    print("Orders:", df["Order_ID"].nunique())
    print("Units:", int(df["Quantity"].sum()))

    monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Sales"].sum()
    monthly.index = monthly.index.astype(str)
    monthly.plot(kind="line", marker="o", title="Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    region = df.groupby("Region")[["Sales", "Profit"]].sum().sort_values(
        "Sales", ascending=False
    )
    print("\nRegion performance:\n", region)

    category = df.groupby("Category")[["Sales", "Profit", "Quantity"]].sum().sort_values(
        "Sales", ascending=False
    )
    print("\nCategory performance:\n", category)

if __name__ == "__main__":
    main()
