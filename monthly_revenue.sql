SELECT substr(order_date,1,7) AS month, SUM(revenue) AS revenue FROM sales GROUP BY month ORDER BY month;
