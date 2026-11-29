SELECT COUNT(*) AS orders, SUM(quantity*unit_price) AS revenue FROM sales;
SELECT product, SUM(quantity*unit_price) AS revenue FROM sales GROUP BY product ORDER BY revenue DESC;
SELECT category, SUM(quantity*unit_price) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC;
SELECT substr(order_date,1,7) AS month, SUM(quantity*unit_price) AS revenue FROM sales GROUP BY month ORDER BY month;
SELECT region, SUM(quantity*unit_price) AS revenue FROM sales GROUP BY region ORDER BY revenue DESC;
