
-- =============================================
-- RETAIL SALES & INVENTORY ANALYTICS
-- SQL BUSINESS ANALYSIS
-- =============================================

-- 1. Overall Business Performance
SELECT
    SUM(s.Units) AS total_units_sold,
    ROUND(SUM(s.Units * p.Product_Price), 2) AS total_revenue,
    ROUND(SUM(s.Units * p.Product_Cost), 2) AS estimated_cost,
    ROUND(
        SUM(s.Units * (p.Product_Price - p.Product_Cost)),
        2
    ) AS estimated_profit,
    ROUND(
        SUM(s.Units * (p.Product_Price - p.Product_Cost))
        * 100.0 / SUM(s.Units * p.Product_Price),
        2
    ) AS profit_margin_percentage
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID;

-- 2. Monthly Sales Trend
SELECT
    strftime('%Y-%m', s.Date) AS sales_month,
    SUM(s.Units) AS total_units,
    ROUND(SUM(s.Units * p.Product_Price), 2) AS revenue,
    ROUND(
        SUM(s.Units * (p.Product_Price - p.Product_Cost)),
        2
    ) AS estimated_profit
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY strftime('%Y-%m', s.Date)
ORDER BY sales_month;

-- 3. Top 10 Products by Revenue
SELECT
    p.Product_ID,
    p.Product_Name,
    p.Product_Category,
    SUM(s.Units) AS total_units,
    ROUND(SUM(s.Units * p.Product_Price), 2) AS revenue
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY
    p.Product_ID,
    p.Product_Name,
    p.Product_Category
ORDER BY revenue DESC
LIMIT 10;

-- 4. Product Category Performance
SELECT
    p.Product_Category,
    SUM(s.Units) AS total_units,
    ROUND(SUM(s.Units * p.Product_Price), 2) AS revenue,
    ROUND(
        SUM(s.Units * (p.Product_Price - p.Product_Cost)),
        2
    ) AS estimated_profit
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY p.Product_Category
ORDER BY revenue DESC;

-- 5. Sales Performance by City
SELECT
    st.Store_City,
    COUNT(DISTINCT st.Store_ID) AS total_stores,
    SUM(s.Units) AS total_units,
    ROUND(SUM(s.Units * p.Product_Price), 2) AS revenue
FROM sales s
JOIN stores st
    ON s.Store_ID = st.Store_ID
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY st.Store_City
ORDER BY revenue DESC;

-- 6. Inventory Overview
SELECT
    COUNT(*) AS total_inventory_records,
    SUM(Stock_On_Hand) AS total_stock,
    SUM(CASE
        WHEN Stock_On_Hand = 0 THEN 1
        ELSE 0
    END) AS zero_stock_records,
    ROUND(
        SUM(CASE
            WHEN Stock_On_Hand = 0 THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*),
        2
    ) AS zero_stock_percentage
FROM inventory;
-- 7. Sales Referential Integrity Check
SELECT
    COUNT(*) AS total_sales_records,
    SUM(Units) AS total_sales_units,

    SUM(CASE
        WHEN Product_ID = 0 THEN 1
        ELSE 0
    END) AS invalid_product_records,

    SUM(CASE
        WHEN Store_ID = 0 THEN 1
        ELSE 0
    END) AS invalid_store_records,

    SUM(CASE
        WHEN Product_ID = 0 OR Store_ID = 0 THEN 1
        ELSE 0
    END) AS records_with_invalid_reference,

    SUM(CASE
        WHEN Product_ID = 0 OR Store_ID = 0 THEN Units
        ELSE 0
    END) AS units_with_invalid_reference

FROM sales;