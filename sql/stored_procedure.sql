USE  ventas_db;
GO

CREATE PROCEDURE sp_load_country(
  @CountryId INT,
  @CountryName VARCHAR(25)
)
AS
BEGIN
  IF NOT EXISTS (SELECT 1 FROM Countries WHERE CountryID = @CountryId)
  BEGIN
    INSERT INTO Countries (CountryID, CountryName)
    VALUES (@CountryId, @CountryName);
  END
END
GO

CREATE PROCEDURE sp_load_category(
  @CategoryId INT,
  @CategoryName VARCHAR(25)
)
AS
BEGIN
  IF NOT EXISTS (SELECT 1 FROM Categories WHERE CategoryID = @CategoryId)
  BEGIN
    INSERT INTO Categories (CategoryID, CategoryName)
    VALUES (@CategoryId, @CategoryName);
  END
END
GO

CREATE PROCEDURE sp_load_city(
  @CityId INT,
  @CountryId INT,
  @CityName VARCHAR(25)
)
AS
BEGIN
  IF NOT EXISTS (SELECT 1 FROM Cities WHERE CityID = @CityId)
  BEGIN
    INSERT INTO Cities (CityID, CityName, CountryID)
    VALUES (@CityId, @CityName, @CountryId);
  END
END
GO

CREATE PROCEDURE sp_load_customer(
  @CustomerID INT,
  @FirstName VARCHAR(50),
  @LastName VARCHAR(50),
  @Email VARCHAR(100),
  @Phone VARCHAR(50),
  @CountryID INT
)
AS
BEGIN
  IF NOT EXISTS (SELECT 1 FROM Customers WHERE CustomerID = @CustomerID)
  BEGIN
    INSERT INTO Customers (CustomerID, FirstName, LastName, Email, Phone, CountryID)
    VALUES (@CustomerID, @FirstName, @LastName, @Email, @Phone, @CountryID);
  END
END
GO

CREATE PROCEDURE sp_load_product(
  @ProductID INT,
  @ProductName VARCHAR(150),
  @CategoryID INT,
  @Price DECIMAL(10,2),
  @Stock INT
)
AS
BEGIN
  IF NOT EXISTS (SELECT 1 FROM Products WHERE ProductID = @ProductID)
  BEGIN
    INSERT INTO Products (ProductID, ProductName, CategoryID, Price, Stock)
    VALUES (@ProductID, @ProductName, @CategoryID, @Price, @Stock);
  END
END
GO

CREATE PROCEDURE sp_load_order(
  @OrderID INT,
  @CustomerID INT,
  @OrderDate DATE,
  @Status VARCHAR(20)
)
AS
BEGIN
  IF NOT EXISTS (SELECT 1 FROM Orders WHERE OrderID = @OrderID)
  BEGIN
    INSERT INTO Orders (OrderID, CustomerID, OrderDate, Status)
    VALUES (@OrderID, @CustomerID, @OrderDate, @Status);
  END
END
GO

CREATE PROCEDURE sp_load_order_detail(
  @OrderID INT,
  @ProductID INT,
  @Quantity INT,
  @TotalPrice DECIMAL(10,2)
)
AS
BEGIN
  -- Nota: En tablas de relación, validamos por la llave primaria compuesta
  IF NOT EXISTS (SELECT 1 FROM Order_Details WHERE OrderID = @OrderID AND ProductID = @ProductID)
  BEGIN
    INSERT INTO Order_Details (OrderID, ProductID, Quantity, TotalPrice)
    VALUES (@OrderID, @ProductID, @Quantity, @TotalPrice);
  END
END
GO