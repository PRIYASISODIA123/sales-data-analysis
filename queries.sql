-- Har query ke upar "-- name: <naam>" likha hai. Python script isse padh kar chalati hai.
-- Table name: sales  (SQLite syntax)

-- name: 01_overall_kpis
SELECT ROUND(SUM(sales), 2)                         AS total_sales,
       ROUND(SUM(profit), 2)                        AS total_profit,
       COUNT(DISTINCT order_id)                     AS total_orders,
       COUNT(DISTINCT customer_id)                  AS total_customers,
       ROUND(SUM(profit) * 100.0 / SUM(sales), 2)   AS profit_margin_pct
FROM sales;

-- name: 02_yearly_sales_growth
WITH yearly AS (
    SELECT year, ROUND(SUM(sales), 2) AS sales, ROUND(SUM(profit), 2) AS profit
    FROM sales
    GROUP BY year
)
SELECT year, sales, profit,
       ROUND((sales - LAG(sales) OVER (ORDER BY year)) * 100.0
             / LAG(sales) OVER (ORDER BY year), 2) AS sales_growth_pct
FROM yearly
ORDER BY year;

-- name: 03_monthly_running_total
SELECT year_month,
       ROUND(SUM(sales), 2) AS monthly_sales,
       ROUND(SUM(SUM(sales)) OVER (ORDER BY year_month), 2) AS running_total
FROM sales
GROUP BY year_month
ORDER BY year_month;

-- name: 04_category_performance
SELECT category,
       ROUND(SUM(sales), 2)  AS sales,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS margin_pct
FROM sales
GROUP BY category
ORDER BY profit DESC;

-- name: 05_loss_making_sub_categories
SELECT sub_category,
       ROUND(SUM(sales), 2)  AS sales,
       ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY sub_category
HAVING SUM(profit) < 0
ORDER BY profit;

-- name: 06_region_rank_by_profit
SELECT region,
       ROUND(SUM(sales), 2)  AS sales,
       ROUND(SUM(profit), 2) AS profit,
       RANK() OVER (ORDER BY SUM(profit) DESC) AS profit_rank
FROM sales
GROUP BY region;

-- name: 07_top_10_products_by_sales
SELECT product_name,
       ROUND(SUM(sales), 2)  AS sales,
       ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY product_name
ORDER BY sales DESC
LIMIT 10;

-- name: 08_discount_vs_profit
SELECT CASE WHEN discount = 0     THEN '1. No discount'
            WHEN discount <= 0.20 THEN '2. Up to 20%'
            WHEN discount <= 0.40 THEN '3. 21-40%'
            ELSE                       '4. Above 40%' END AS discount_band,
       COUNT(*)              AS line_items,
       ROUND(SUM(sales), 2)  AS sales,
       ROUND(SUM(profit), 2) AS profit
FROM sales
GROUP BY discount_band
ORDER BY discount_band;

-- name: 09_top_5_customers_per_segment
WITH customer_sales AS (
    SELECT segment, customer_name, ROUND(SUM(sales), 2) AS sales
    FROM sales
    GROUP BY segment, customer_name
),
ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY segment ORDER BY sales DESC) AS rn
    FROM customer_sales
)
SELECT segment, customer_name, sales
FROM ranked
WHERE rn <= 5
ORDER BY segment, rn;

-- name: 10_shipping_mode_summary
SELECT ship_mode,
       COUNT(DISTINCT order_id)      AS orders,
       ROUND(AVG(ship_days), 2)      AS avg_ship_days,
       ROUND(SUM(profit), 2)         AS profit
FROM sales
GROUP BY ship_mode
ORDER BY avg_ship_days;
