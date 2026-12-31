
-- FINANCIAL PERFORMANCE ANALYSIS
-- Database: financial_analytics
-- Table: financial_transactions

-- 1. Overall financial KPIs
SELECT
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(cost_of_goods_sold), 2) AS total_cogs,
    ROUND(SUM(gross_profit), 2) AS gross_profit,
    ROUND(SUM(operating_expense), 2) AS operating_expenses,
    ROUND(SUM(net_profit), 2) AS net_profit,
    ROUND(100 * SUM(net_profit) /
          NULLIF(SUM(revenue), 0), 2) AS net_profit_margin_pct
FROM financial_transactions;

-- 2. Monthly revenue and profit
SELECT
    DATE_FORMAT(date, '%Y-%m') AS month,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(net_profit), 2) AS net_profit
FROM financial_transactions
GROUP BY DATE_FORMAT(date, '%Y-%m')
ORDER BY month;

-- 3. Best products by net profit
SELECT
    product,
    category,
    SUM(units_sold) AS units,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(net_profit), 2) AS net_profit
FROM financial_transactions
GROUP BY product, category
ORDER BY net_profit DESC;

-- 4. Regional performance
SELECT
    region,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(net_profit), 2) AS net_profit
FROM financial_transactions
GROUP BY region
ORDER BY revenue DESC;

-- 5. Products with negative net profit
SELECT
    product,
    ROUND(SUM(net_profit), 2) AS net_profit
FROM financial_transactions
GROUP BY product
HAVING SUM(net_profit) < 0;

-- 6. Year-over-year revenue
SELECT
    YEAR(date) AS year,
    ROUND(SUM(revenue), 2) AS revenue
FROM financial_transactions
GROUP BY YEAR(date)
ORDER BY year;
