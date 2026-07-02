USE ventas_db
GO

CREATE VIEW customer_view AS
SELECT
    CONCAT(cust.FirstName, ' ', cust.LastName) AS FullName,
    cust.Email,
    cust.Phone,
    coun.CountryName AS Country,
    ct.CityName AS City
FROM Customers AS cust
LEFT JOIN Countries AS coun ON cust.CountryID = coun.CountryID
LEFT JOIN Cities AS ct ON cust.CityID = ct.CityID;
GO

CREATE VIEW top_products_view AS
SELECT
    p.ProductID,
    p.ProductName,
    c.CategoryName,
    SUM(od.Quantity) AS TotalQuantity,
    SUM(od.TotalPrice) AS TotalRevenue,
    COUNT(DISTINCT od.OrderID) AS NumberOfOrders
FROM Products AS p
INNER JOIN Categories AS c ON p.CategoryID = c.CategoryID
INNER JOIN Order_Details AS od ON p.ProductID = od.ProductID
GROUP BY p.ProductID, p.ProductName, c.CategoryName;
GO

CREATE VIEW sales_by_product_view AS
SELECT
    p.ProductID,
    p.ProductName,
    c.CategoryName,
    SUM(od.Quantity) AS TotalQuantity,
    SUM(od.TotalPrice) AS TotalSales
FROM Products AS p
INNER JOIN Categories AS c ON p.CategoryID = c.CategoryID
INNER JOIN Order_Details AS od ON p.ProductID = od.ProductID
GROUP BY p.ProductID, p.ProductName, c.CategoryName;
GO

CREATE VIEW sales_by_customer_view AS
SELECT
    cust.CustomerID,
    CONCAT(cust.FirstName, ' ', cust.LastName) AS FullName,
    coun.CountryName AS Country,
    ct.CityName AS City,
    COUNT(DISTINCT o.OrderID) AS TotalOrders,
    SUM(od.TotalPrice) AS TotalSales
FROM Customers AS cust
INNER JOIN Orders AS o ON cust.CustomerID = o.CustomerID
INNER JOIN Order_Details AS od ON o.OrderID = od.OrderID
LEFT JOIN Countries AS coun ON cust.CountryID = coun.CountryID
LEFT JOIN Cities AS ct ON cust.CityID = ct.CityID
GROUP BY cust.CustomerID, cust.FirstName, cust.LastName, coun.CountryName, ct.CityName;
GO

CREATE VIEW sales_by_month_view AS
SELECT
    YEAR(o.OrderDate) AS Year,
    MONTH(o.OrderDate) AS Month,
    COUNT(DISTINCT o.OrderID) AS TotalOrders,
    SUM(od.Quantity) AS TotalQuantity,
    SUM(od.TotalPrice) AS TotalSales
FROM Orders AS o
INNER JOIN Order_Details AS od ON o.OrderID = od.OrderID
GROUP BY YEAR(o.OrderDate), MONTH(o.OrderDate);
GO

CREATE VIEW top_5_products_view AS
SELECT TOP 5
    p.ProductID,
    p.ProductName,
    c.CategoryName,
    SUM(od.Quantity) AS TotalQuantity,
    SUM(od.TotalPrice) AS TotalSales
FROM Products AS p
INNER JOIN Categories AS c ON p.CategoryID = c.CategoryID
INNER JOIN Order_Details AS od ON p.ProductID = od.ProductID
GROUP BY p.ProductID, p.ProductName, c.CategoryName
ORDER BY TotalQuantity DESC;
GO

CREATE VIEW top_5_customers_view AS
SELECT TOP 5
    cust.CustomerID,
    CONCAT(cust.FirstName, ' ', cust.LastName) AS FullName,
    coun.CountryName AS Country,
    ct.CityName AS City,
    COUNT(DISTINCT o.OrderID) AS TotalOrders,
    SUM(od.TotalPrice) AS TotalSales
FROM Customers AS cust
INNER JOIN Orders AS o ON cust.CustomerID = o.CustomerID
INNER JOIN Order_Details AS od ON o.OrderID = od.OrderID
LEFT JOIN Countries AS coun ON cust.CountryID = coun.CountryID
LEFT JOIN Cities AS ct ON cust.CityID = ct.CityID
GROUP BY cust.CustomerID, cust.FirstName, cust.LastName, coun.CountryName, ct.CityName
ORDER BY TotalSales DESC;
GO