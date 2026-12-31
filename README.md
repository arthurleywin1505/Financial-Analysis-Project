# Financial Performance & Profitability Analysis

## Project goal
Analyze transaction-level financial data to understand revenue, cost of goods sold (COGS), gross profit, operating expenses, net profit, product performance, regional performance and monthly trends.

**Dataset note:** `data/financial_data.csv` is synthetic, generated for portfolio practice. It is not real company financial data.

## Dataset
1,800 synthetic transactions covering 2023–2025. Currency values are illustrative USD amounts.

Key fields:
- `transaction_id`, `date`, `region`, `product`, `category`
- `units_sold`, `unit_price`, `unit_cost`, `discount_pct`
- `revenue`, `cost_of_goods_sold`, `gross_profit`
- `operating_expense`, `net_profit`

Definitions:
- Revenue = units sold × unit price × (1 − discount)
- Gross profit = revenue − COGS
- Net profit = gross profit − operating expenses
- Net profit margin = net profit ÷ revenue × 100

## Run on Windows (VS Code)
1. Install Python 3.10+ and open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:
   `py -m venv .venv`
4. Activate it in PowerShell:
   `.venv\Scripts\Activate.ps1`
   If PowerShell blocks activation, use Command Prompt:
   `.venv\Scripts\activate.bat`
5. Install libraries:
   `python -m pip install -r requirements.txt`
6. Run:
   `python python_analysis/financial_analysis.py`

The script prints KPIs and creates cleaned data, summary CSVs and PNG charts in `output/`.

## SQL Analysis

Database: MySQL  
Schema: financial_analytics  
Table: financial_transactions

The SQL scripts cover:

- Overall financial KPIs
- Monthly revenue and profit
- Product profitability
- Regional performance
- Products with negative profit
- Year-over-year revenue

Run the SQL scripts using MySQL Workbench after importing the dataset.

For SQLite command-line users, a convenient alternative is to import the CSV using DB Browser for SQLite's **Import → Table from CSV file** option. Ensure the table name is `financial_transactions`.

## Excel
Open `data/financial_data.csv`.
Suggested analysis:
- Insert PivotTable: Rows = Month (group Date by Months), Values = Sum of Revenue and Net Profit.
- Product PivotTable: Rows = Product, Values = Sum of Revenue and Net Profit.
- Region PivotTable: Rows = Region, Values = Sum of Revenue.
- Add slicers for Region and Category.
- Format financial fields as currency and `discount_pct` as percentage.

## Power BI dashboard
1. Get Data → Text/CSV → select `data/financial_data.csv`.
2. Set `date` to Date, numeric fields to Decimal Number / Whole Number.
3. Create these DAX measures:

```DAX
Total Revenue = SUM(financial_data[revenue])
Total COGS = SUM(financial_data[cost_of_goods_sold])
Gross Profit = SUM(financial_data[gross_profit])
Operating Expenses = SUM(financial_data[operating_expense])
Net Profit = SUM(financial_data[net_profit])
Net Profit Margin % = DIVIDE([Net Profit], [Total Revenue], 0)
```

4. Build visuals:
- Cards: Total Revenue, Net Profit, Net Profit Margin %
- Line chart: Date (Month) vs Revenue and Net Profit
- Bar chart: Product vs Net Profit
- Column chart: Region vs Revenue
- Donut chart: Category vs Revenue
- Slicers: Date, Region, Category

## Tableau
Connect to the CSV. Create:
- KPI sheets for Revenue, Net Profit and Net Profit Margin
- Monthly trend: continuous Month(Date) on Columns, SUM(Revenue) and SUM(Net Profit) on Rows
- Product profitability: Product vs SUM(Net Profit)
- Regional revenue: Region vs SUM(Revenue)
- Dashboard filters: Date, Region, Category

## Portfolio deliverables
- Python analysis script
- SQL schema and analytical queries
- Cleaned dataset and summary CSVs
- Three charts
- Power BI or Tableau dashboard screenshot
- README with business findings

## Suggested business questions
1. Which month generated the highest revenue?
2. Which product generated the highest net profit?
3. Which region generated the highest revenue?
4. What is the overall net profit margin?
5. Did revenue and net profit move in the same direction?

Do not claim conclusions until you have run the analysis and verified the output.
