SELECT region, COUNT(*) AS orders, SUM(revenue) AS revenue FROM sales GROUP BY region ORDER BY revenue DESC;
