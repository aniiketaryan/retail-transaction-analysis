-- Business questions answered in SQL (SQLite)

-- Q1. Monthly revenue (GMV) trend
SELECT strftime('%Y-%m', InvoiceDate) AS month,
       ROUND(SUM(Revenue), 2)        AS gmv
FROM sales GROUP BY month ORDER BY month;

-- Q2. Top 10 customers by total spend
SELECT "Customer ID" AS customer, COUNT(DISTINCT Invoice) AS orders,
       ROUND(SUM(Revenue), 2) AS total_spend
FROM sales GROUP BY customer ORDER BY total_spend DESC LIMIT 10;

-- Q3. Repeat vs one-time customers
SELECT CASE WHEN orders = 1 THEN 'one-time' ELSE 'repeat' END AS customer_type,
       COUNT(*) AS customers
FROM (SELECT "Customer ID", COUNT(DISTINCT Invoice) AS orders
      FROM sales GROUP BY "Customer ID") t
GROUP BY customer_type;

-- Q4. Revenue by country (top 10)
SELECT Country, ROUND(SUM(Revenue), 2) AS revenue
FROM sales GROUP BY Country ORDER BY revenue DESC LIMIT 10;
