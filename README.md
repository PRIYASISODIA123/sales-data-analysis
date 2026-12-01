# Sales Data Analysis (Python + SQL)

End-to-end analysis of retail sales data to find what drives revenue and profit, and where the business is losing money.

## Business questions
1. How are sales and profit trending year over year?
2. Which categories, sub-categories and regions make or lose money?
3. Do discounts help or hurt profit?
4. Who are the top customers and products?

## Dataset
- Sample Superstore retail dataset (public sample data, not real company data)
- 9,994 order lines | 5,009 orders | 793 customers | Jan 2015 - Dec 2018
- The raw file had 806 junk rows at the end (an unrelated "Yes" + order-id table) and 11 missing postal codes. Both are handled in `src/clean_data.py`.

## Tools
Python (Pandas, NumPy, Matplotlib, Seaborn), SQL (SQLite: CTEs, window functions, CASE WHEN), VS Code, Git/GitHub

## Project structure
```
sales-data-analysis/
├── main.py                  # runs the whole pipeline
├── requirements.txt
├── data/
│   ├── raw/superstore.csv
│   └── processed/           # created when you run main.py
├── sql/queries.sql          # 10 business queries
├── src/
│   ├── clean_data.py        # cleaning + feature engineering
│   ├── sql_analysis.py      # runs the SQL queries
│   └── visualize.py         # creates charts
└── outputs/
    ├── charts/
    └── tables/
```

## How to run
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python main.py
```

## Key findings
- **Overall:** $2.30M sales, $286K profit, 12.5% profit margin.
- **Growth:** sales dipped 2.8% in 2016, then grew 29.5% in 2017 and 20.4% in 2018.
- **Seasonality:** sales peak between September and December every year (highest month: Nov 2018, about $118K).
- **Furniture is the weak spot:** $742K in sales but only a 2.5% margin, versus about 17% for Technology and Office Supplies.
- **Loss-making sub-categories:** Tables (-$17.7K), Bookcases (-$3.5K) and Supplies (-$1.2K).
- **Discounts hurt profit:** orders with no discount earned $321K profit, while discounts above 20% lost about $135K combined (21-40%: -$35.8K, above 40%: -$99.6K).
- **Regions:** West is the most profitable ($108K). Central sells more than South ($501K vs $392K) but earns less profit ($40K vs $47K).

## Recommendations
1. Cap discounts at 20% and review pricing for Tables and Bookcases.
2. Focus inventory and marketing on the September to December peak.
3. Investigate why Central converts sales to profit less efficiently than other regions.

## Charts
![Monthly sales](outputs/charts/01_monthly_sales_trend.png)
![Discount vs profit](outputs/charts/05_discount_vs_profit.png)
![Sub-category profit](outputs/charts/03_subcategory_profit.png)
