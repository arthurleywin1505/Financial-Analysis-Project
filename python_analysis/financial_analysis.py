from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "financial_data.csv"
OUT = ROOT / "output"
CHARTS = OUT / "charts"
OUT.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(DATA, parse_dates=["date"])
    required = ["transaction_id", "date", "region", "product", "category",
                "units_sold", "revenue", "cost_of_goods_sold",
                "gross_profit", "operating_expense", "net_profit"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Basic data-quality checks
    df = df.drop_duplicates(subset="transaction_id")
    df = df.dropna(subset=["date", "revenue", "net_profit"])
    numeric = ["units_sold", "revenue", "cost_of_goods_sold",
               "gross_profit", "operating_expense", "net_profit"]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=numeric)
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["year"] = df["date"].dt.year

    # KPIs
    revenue = df["revenue"].sum()
    cogs = df["cost_of_goods_sold"].sum()
    gross_profit = df["gross_profit"].sum()
    opex = df["operating_expense"].sum()
    net_profit = df["net_profit"].sum()
    margin = (net_profit / revenue * 100) if revenue else 0
    print("\\nFINANCIAL PERFORMANCE SUMMARY")
    print("-" * 40)
    print(f"Transactions       : {len(df):,}")
    print(f"Total revenue      : ${revenue:,.2f}")
    print(f"Cost of goods sold : ${cogs:,.2f}")
    print(f"Gross profit       : ${gross_profit:,.2f}")
    print(f"Operating expenses : ${opex:,.2f}")
    print(f"Net profit         : ${net_profit:,.2f}")
    print(f"Net profit margin  : {margin:.2f}%")

    monthly = df.groupby("month", as_index=False).agg(
        revenue=("revenue","sum"),
        gross_profit=("gross_profit","sum"),
        operating_expense=("operating_expense","sum"),
        net_profit=("net_profit","sum"),
        units_sold=("units_sold","sum"),
        transactions=("transaction_id","count")
    )
    products = df.groupby(["product","category"], as_index=False).agg(
        revenue=("revenue","sum"),
        net_profit=("net_profit","sum"),
        units_sold=("units_sold","sum")
    ).sort_values("net_profit", ascending=False)
    regions = df.groupby("region", as_index=False).agg(
        revenue=("revenue","sum"), net_profit=("net_profit","sum")
    ).sort_values("revenue", ascending=False)

    df.to_csv(OUT/"cleaned_financial_data.csv", index=False)
    monthly.to_csv(OUT/"monthly_summary.csv", index=False)
    products.to_csv(OUT/"product_summary.csv", index=False)
    regions.to_csv(OUT/"region_summary.csv", index=False)

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12,5))
    plt.plot(monthly["month"], monthly["revenue"], marker="o", label="Revenue")
    plt.plot(monthly["month"], monthly["net_profit"], marker="o", label="Net profit")
    plt.title("Monthly Revenue and Net Profit")
    plt.xlabel("Month"); plt.ylabel("Amount ($)")
    plt.xticks(rotation=60); plt.legend(); plt.tight_layout()
    plt.savefig(CHARTS/"monthly_revenue_profit.png", dpi=150); plt.close()

    plt.figure(figsize=(10,5))
    fig, ax = plt.subplots(figsize=(10,5))
    ax.barh(products["product"], products["net_profit"])
    ax.set_title("Net Profit by Product")
    ax.set_xlabel("Net profit ($)")
    ax.set_ylabel("Product")
    ax.invert_yaxis()
    fig.tight_layout()
    fig.savefig(CHARTS/"profit_by_product.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(regions["region"], regions["revenue"])
    ax.set_title("Revenue by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Revenue ($)")
    fig.tight_layout()
    fig.savefig(CHARTS/"revenue_by_region.png", dpi=150)
    plt.close(fig)

    print("\\nTOP PRODUCTS BY NET PROFIT")
    print(products.head(5).to_string(index=False))
    print("\\nREGIONAL PERFORMANCE")
    print(regions.to_string(index=False))
    print(f"\\nFiles saved in: {OUT}")

if __name__ == "__main__":
    main()
