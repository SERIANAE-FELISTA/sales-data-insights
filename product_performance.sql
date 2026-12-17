SELECT product, SUM(quantity) AS units, SUM(revenue) AS revenue FROM sales GROUP BY product ORDER BY revenue DESC;
