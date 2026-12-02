-- SQLite-compatible table definition for the processed dataset.
CREATE TABLE IF NOT EXISTS orders_cleaned (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    order_month TEXT NOT NULL,
    order_year INTEGER NOT NULL,
    customer_id TEXT,
    customer_segment TEXT,
    city TEXT,
    state TEXT,
    sales_channel TEXT,
    category TEXT,
    sub_category TEXT,
    product TEXT,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price > 0),
    discount_pct REAL NOT NULL,
    gross_sales REAL NOT NULL,
    discount_amount REAL NOT NULL,
    net_sales REAL NOT NULL,
    cost_rate REAL NOT NULL,
    cost_of_goods REAL NOT NULL,
    profit REAL NOT NULL,
    profit_margin REAL NOT NULL,
    payment_method TEXT,
    shipping_days REAL,
    delivery_status TEXT,
    on_time_delivery INTEGER,
    product_rating REAL
);

CREATE INDEX IF NOT EXISTS idx_orders_date ON orders_cleaned(order_date);
CREATE INDEX IF NOT EXISTS idx_orders_state_category ON orders_cleaned(state, category);
CREATE INDEX IF NOT EXISTS idx_orders_status ON orders_cleaned(delivery_status);
