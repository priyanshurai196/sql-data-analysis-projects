from __future__ import annotations

from pathlib import Path
import subprocess
import sys

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "processed" / "orders_cleaned.csv"

st.set_page_config(page_title="E-commerce Performance | Analytics", page_icon="📊", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1.7rem; padding-bottom: 2.4rem; max-width: 1500px;}
[data-testid="stMetric"] {background: linear-gradient(135deg, rgba(34,75,95,.32), rgba(24,39,52,.50)); border: 1px solid rgba(120,160,180,.18); padding: 15px 17px; border-radius: 13px;}
[data-testid="stMetricLabel"] {color: #a9bdca; font-size: .88rem;}
[data-testid="stMetricValue"] {color: #f4f8fb; font-weight: 700;}
.hero {padding: 1.3rem 1.5rem; border: 1px solid rgba(100,160,180,.24); border-radius: 18px; background: linear-gradient(110deg, rgba(18,55,73,.9), rgba(20,33,48,.92)); margin-bottom: 1.1rem;}
.hero h1 {margin: 0 0 .35rem 0; font-size: 2rem; color: #f4f8fb;}
.hero p {margin: 0; color: #b5c8d2;}
.section-note {color: #8fa8b8; font-size: .85rem;}
</style>
""", unsafe_allow_html=True)


def load_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "generate_data.py")], check=True)
        subprocess.run([sys.executable, str(ROOT / "scripts" / "etl.py")], check=True)
    frame = pd.read_csv(DATA_PATH, parse_dates=["order_date"])
    frame["on_time_delivery"] = frame["on_time_delivery"].astype(str).str.lower().eq("true")
    return frame


@st.cache_data
def cached_data() -> pd.DataFrame:
    return load_data()


df = cached_data()

st.markdown("""
<div class="hero">
  <h1>🛍️ E-commerce Sales & Operations</h1>
  <p>Executive view of revenue, profitability, customer orders and fulfilment performance · Synthetic portfolio dataset</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("Dashboard Filters")
    st.caption("All charts and KPIs respond to the selected filters.")
    min_date, max_date = df["order_date"].min().date(), df["order_date"].max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    states = sorted(df["state"].dropna().unique().tolist())
    selected_states = st.multiselect("State", states, default=states)
    categories = sorted(df["category"].dropna().unique().tolist())
    selected_categories = st.multiselect("Category", categories, default=categories)
    channels = sorted(df["sales_channel"].dropna().unique().tolist())
    selected_channels = st.multiselect("Sales channel", channels, default=channels)
    statuses = sorted(df["delivery_status"].dropna().unique().tolist())
    selected_statuses = st.multiselect("Order status", statuses, default=statuses)
    st.divider()
    st.caption("Data: generated sample transactions (2024–2025). Values are illustrative, not actual company results.")

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

filtered = df[
    df["order_date"].dt.date.between(start_date, end_date)
    & df["state"].isin(selected_states)
    & df["category"].isin(selected_categories)
    & df["sales_channel"].isin(selected_channels)
    & df["delivery_status"].isin(selected_statuses)
].copy()

orders = filtered["order_id"].nunique()
revenue = filtered["net_sales"].sum()
profit = filtered["profit"].sum()
margin = profit / revenue if revenue else 0
avg_order_value = revenue / orders if orders else 0
completed = filtered[filtered["delivery_status"] == "Delivered"]
on_time_rate = completed["on_time_delivery"].mean() if len(completed) else 0
return_rate = (filtered["delivery_status"].eq("Returned").sum() / orders) if orders else 0

k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Net Revenue", f"₹{revenue:,.0f}")
k2.metric("Orders", f"{orders:,}")
k3.metric("Profit", f"₹{profit:,.0f}")
k4.metric("Profit Margin", f"{margin:.1%}")
k5.metric("Avg. Order Value", f"₹{avg_order_value:,.0f}")
k6.metric("On-time Delivery", f"{on_time_rate:.1%}")

st.markdown("<p class='section-note'>Revenue excludes cancelled and returned orders. On-time delivery is defined as a delivered order shipped within five days.</p>", unsafe_allow_html=True)

monthly = filtered.groupby("order_month", as_index=False).agg(revenue=("net_sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
monthly["month"] = pd.to_datetime(monthly["order_month"] + "-01")
category = filtered.groupby("category", as_index=False).agg(revenue=("net_sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
city = filtered.groupby("city", as_index=False).agg(revenue=("net_sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique")).sort_values("revenue", ascending=True)
status = filtered.groupby("delivery_status", as_index=False).agg(orders=("order_id", "nunique"))
channel = filtered.groupby("sales_channel", as_index=False).agg(revenue=("net_sales", "sum"), orders=("order_id", "nunique"))

left, right = st.columns([1.55, 1])
with left:
    st.subheader("Revenue & Profit Trend")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=monthly["month"], y=monthly["revenue"], mode="lines+markers", name="Revenue", line=dict(width=3)))
    fig.add_trace(go.Scatter(x=monthly["month"], y=monthly["profit"], mode="lines+markers", name="Profit", line=dict(width=2, dash="dot")))
    fig.update_layout(template="plotly_dark", height=350, margin=dict(l=10, r=10, t=25, b=10), legend=dict(orientation="h", y=1.12), xaxis_title=None, yaxis_title="Amount (₹)", hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Revenue by Category")
    fig = px.pie(category, names="category", values="revenue", hole=.62)
    fig.update_layout(template="plotly_dark", height=350, margin=dict(l=10, r=10, t=20, b=10), legend_title=None)
    fig.update_traces(textposition="inside", textinfo="percent")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("City Performance")
    fig = px.bar(city, x="revenue", y="city", orientation="h", color="profit", color_continuous_scale="Blues", hover_data=["orders", "profit"])
    fig.update_layout(template="plotly_dark", height=420, margin=dict(l=5, r=5, t=20, b=5), xaxis_title="Net Revenue (₹)", yaxis_title=None, coloraxis_colorbar_title="Profit")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Order Fulfilment")
    fig = px.bar(status, x="delivery_status", y="orders", color="delivery_status", text="orders")
    fig.update_layout(template="plotly_dark", height=420, margin=dict(l=5, r=5, t=20, b=5), showlegend=False, xaxis_title=None, yaxis_title="Orders")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Sales Channel Mix")
    fig = px.bar(channel.sort_values("revenue", ascending=False), x="sales_channel", y="revenue", color="orders", color_continuous_scale="Teal")
    fig.update_layout(template="plotly_dark", height=330, margin=dict(l=5, r=5, t=20, b=5), xaxis_title=None, yaxis_title="Net Revenue (₹)")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Operational KPIs")
    returned_count = int(filtered["delivery_status"].eq("Returned").sum())
    cancelled_count = int(filtered["delivery_status"].eq("Cancelled").sum())
    op1, op2 = st.columns(2)
    op1.metric("Returned Orders", f"{returned_count:,}", f"{return_rate:.1%} of orders")
    op2.metric("Cancelled Orders", f"{cancelled_count:,}", f"{cancelled_count / orders:.1%} of orders" if orders else "0% of orders")
    avg_shipping = completed["shipping_days"].mean() if len(completed) else 0
    avg_rating = filtered["product_rating"].mean() if len(filtered) else 0
    op3, op4 = st.columns(2)
    op3.metric("Avg. Shipping Days", f"{avg_shipping:.1f}")
    op4.metric("Average Rating", f"{avg_rating:.2f} / 5")
    st.caption("Operational thresholds and cost rates are illustrative assumptions documented in the project README.")

st.subheader("Order-Level Detail")
show_cols = ["order_id", "order_date", "city", "state", "category", "product", "quantity", "net_sales", "profit", "delivery_status", "shipping_days"]
st.dataframe(filtered[show_cols].sort_values("order_date", ascending=False), use_container_width=True, hide_index=True)

csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download filtered data (CSV)", data=csv, file_name="filtered_ecommerce_orders.csv", mime="text/csv")
st.caption(f"Showing {len(filtered):,} records from {len(df):,} cleaned orders · Built with Streamlit, Pandas and Plotly")
