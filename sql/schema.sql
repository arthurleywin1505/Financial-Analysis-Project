-- SQLite-compatible schema
CREATE TABLE IF NOT EXISTS financial_transactions (
    transaction_id TEXT PRIMARY KEY,
    date TEXT NOT NULL,
    region TEXT NOT NULL,
    product TEXT NOT NULL,
    category TEXT NOT NULL,
    units_sold INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    unit_cost REAL NOT NULL,
    discount_pct REAL NOT NULL,
    revenue REAL NOT NULL,
    cost_of_goods_sold REAL NOT NULL,
    gross_profit REAL NOT NULL,
    operating_expense REAL NOT NULL,
    net_profit REAL NOT NULL
);
