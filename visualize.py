"""Step 3: Create charts from the cleaned data and save them in outputs/charts."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # window khole bina charts save karo
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "processed" / "superstore_clean.csv"
CHARTS = ROOT / "outputs" / "charts"
sns.set_style("whitegrid")


def save(name: str):
    plt.tight_layout()
    plt.savefig(CHARTS / name, dpi=150)
    plt.close()
    print(f"Saved chart: {name}")


def main():
    CHARTS.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(CLEAN, parse_dates=["order_date"])

    # 1. Monthly sales trend
    monthly = df.groupby("year_month")["sales"].sum()
    plt.figure(figsize=(12, 4.5))
    plt.plot(monthly.index, monthly.values, marker="o")
    plt.xticks(range(0, len(monthly), 3), monthly.index[::3], rotation=45)
    plt.title("Monthly sales trend"); plt.ylabel("Sales")
    save("01_monthly_sales_trend.png")

    # 2. Sales vs profit by category
    cat = df.groupby("category")[["sales", "profit"]].sum().reset_index().melt(
        id_vars="category", var_name="metric", value_name="amount")
    plt.figure(figsize=(8, 4.5))
    sns.barplot(data=cat, x="category", y="amount", hue="metric")
    plt.title("Sales vs profit by category")
    save("02_category_sales_profit.png")

    # 3. Profit by sub-category (loss makers red)
    sub = df.groupby("sub_category")["profit"].sum().sort_values()
    plt.figure(figsize=(9, 6))
    plt.barh(sub.index, sub.values, color=["#d62728" if v < 0 else "#2ca02c" for v in sub.values])
    plt.title("Profit by sub-category (red = loss-making)"); plt.xlabel("Profit")
    save("03_subcategory_profit.png")

    # 4. Profit by region
    reg = df.groupby("region")["profit"].sum().sort_values(ascending=False)
    plt.figure(figsize=(7, 4.5))
    sns.barplot(x=reg.index, y=reg.values, color="steelblue")
    plt.title("Profit by region"); plt.ylabel("Profit")
    save("04_region_profit.png")

    # 5. Discount vs profit
    bands = pd.cut(df["discount"], bins=[-0.01, 0, 0.2, 0.4, 1],
                   labels=["No discount", "Up to 20%", "21-40%", "Above 40%"])
    disc = df.groupby(bands, observed=True)["profit"].sum()
    plt.figure(figsize=(8, 4.5))
    plt.bar(disc.index.astype(str), disc.values,
            color=["#2ca02c" if v > 0 else "#d62728" for v in disc.values])
    plt.title("Total profit by discount band"); plt.ylabel("Profit")
    save("05_discount_vs_profit.png")

    # 6. Top 10 products by sales
    top = df.groupby("product_name")["sales"].sum().nlargest(10).sort_values()
    plt.figure(figsize=(10, 5.5))
    plt.barh([n[:45] for n in top.index], top.values, color="steelblue")
    plt.title("Top 10 products by sales")
    save("06_top_products.png")


if __name__ == "__main__":
    main()
