
CREATE TABLE IF NOT EXISTS financial_transactions (
    transaction_id VARCHAR(50) PRIMARY KEY,
    date DATE NOT NULL,
    region VARCHAR(50) NOT NULL,
    product VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    units_sold INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    unit_cost DECIMAL(12,2) NOT NULL,
    discount_pct DECIMAL(6,2) NOT NULL,
    revenue DECIMAL(12,2) NOT NULL,
    cost_of_goods_sold DECIMAL(12,2) NOT NULL,
    gross_profit DECIMAL(12,2) NOT NULL,
    operating_expense DECIMAL(12,2) NOT NULL,
    net_profit DECIMAL(12,2) NOT NULL
);
