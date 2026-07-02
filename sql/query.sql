
SELECT * FROM Customers;

SELECT top 10 * FROM Order_Details;

SELECT * FROM Products;

SELECT * FROM Categories;


--- Vista 
-- Total de ventas por producto
SELECT * FROM sales_by_product_view;

-- Total de ventas por cliente
SELECT * FROM sales_by_customer_view;

-- Total de ventas por mes
SELECT * FROM sales_by_month_view;

-- Top 5 productos más vendidos
SELECT * FROM top_5_products_view;

-- Top 5 clientes con más compras
SELECT * FROM top_5_customers_view;