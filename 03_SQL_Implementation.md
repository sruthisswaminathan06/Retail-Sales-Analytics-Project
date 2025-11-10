# SQL Database Implementation Script
## Retail Sales Analytics Database

```sql
-- ============================================================
-- Database Creation & Configuration
-- ============================================================

-- Create Database
CREATE DATABASE RetailSalesDB;
GO

USE RetailSalesDB;
GO

-- ============================================================
-- TABLE CREATION (FACT & DIMENSION TABLES)
-- ============================================================

-- 1. PRODUCT DIMENSION TABLE
CREATE TABLE Products (
    ProductID INT PRIMARY KEY IDENTITY(1,1),
    ProductName NVARCHAR(150) NOT NULL,
    Category NVARCHAR(50) NOT NULL,
    BasePrice DECIMAL(10,2) NOT NULL,
    StockLevel INT,
    ReorderLevel INT,
    CreatedDate DATETIME DEFAULT GETDATE()
);

-- 2. CUSTOMERS DIMENSION TABLE
CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY IDENTITY(1001,1),
    CustomerName NVARCHAR(100) NOT NULL,
    Email NVARCHAR(100),
    Phone NVARCHAR(20),
    Region NVARCHAR(50),
    JoinDate DATETIME DEFAULT GETDATE(),
    LifetimeValue DECIMAL(12,2) DEFAULT 0,
    Status NVARCHAR(20) DEFAULT 'Active'
);

-- 3. SALES PERSONNEL DIMENSION TABLE
CREATE TABLE SalesPersonnel (
    SalesPersonID INT PRIMARY KEY IDENTITY(101,1),
    PersonName NVARCHAR(100) NOT NULL,
    Email NVARCHAR(100),
    Region NVARCHAR(50),
    Department NVARCHAR(50),
    HireDate DATETIME,
    ManagerID INT,
    PerformanceRating DECIMAL(3,2),
    FOREIGN KEY (ManagerID) REFERENCES SalesPersonnel(SalesPersonID)
);

-- 4. TRANSACTIONS FACT TABLE (Primary Table)
CREATE TABLE Transactions (
    TransactionID INT PRIMARY KEY IDENTITY(1001,1),
    TransactionDate DATETIME NOT NULL,
    CustomerID INT NOT NULL,
    ProductID INT NOT NULL,
    Category NVARCHAR(50),
    Quantity INT NOT NULL,
    UnitPrice DECIMAL(10,2) NOT NULL,
    TotalSales DECIMAL(10,2) NOT NULL,
    Region NVARCHAR(50),
    SalesPersonID INT,
    TransactionStatus NVARCHAR(20) DEFAULT 'Completed',
    CreatedDate DATETIME DEFAULT GETDATE(),
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID),
    FOREIGN KEY (SalesPersonID) REFERENCES SalesPersonnel(SalesPersonID)
);

-- ============================================================
-- INDEXES FOR PERFORMANCE OPTIMIZATION
-- ============================================================

CREATE INDEX IDX_Transactions_Date ON Transactions(TransactionDate);
CREATE INDEX IDX_Transactions_Region ON Transactions(Region);
CREATE INDEX IDX_Transactions_Category ON Transactions(Category);
CREATE INDEX IDX_Transactions_SalesPersonID ON Transactions(SalesPersonID);
CREATE INDEX IDX_Transactions_Status ON Transactions(TransactionStatus);

-- ============================================================
-- SAMPLE DATA INSERTION
-- ============================================================

-- Insert Product Data
INSERT INTO Products (ProductName, Category, BasePrice, StockLevel, ReorderLevel)
VALUES 
('Laptop Pro', 'Electronics', 1299.99, 45, 10),
('Wireless Mouse', 'Electronics', 29.99, 150, 30),
('USB-C Cable', 'Electronics', 15.99, 200, 50),
('Winter Jacket', 'Clothing', 89.99, 60, 15),
('Casual Shirt', 'Clothing', 39.99, 120, 25),
('Sports Shoes', 'Clothing', 79.99, 80, 20),
('Desk Lamp', 'Home', 49.99, 70, 15),
('Coffee Maker', 'Home', 129.99, 40, 10),
('Wall Clock', 'Home', 34.99, 90, 20),
('Yoga Mat', 'Sports', 24.99, 100, 25),
('Running Shoes', 'Sports', 99.99, 55, 15),
('Basketball', 'Sports', 34.99, 75, 20),
('The Hobbit', 'Books', 14.99, 80, 20),
('Data Science 101', 'Books', 49.99, 45, 10),
('Python Guide', 'Books', 39.99, 60, 15);

-- Insert Sales Personnel Data
INSERT INTO SalesPersonnel (PersonName, Email, Region, Department, HireDate, PerformanceRating)
VALUES 
('John Smith', 'john.smith@company.com', 'North', 'Sales', '2021-01-15', 4.5),
('Sarah Johnson', 'sarah.johnson@company.com', 'South', 'Sales', '2020-03-20', 4.8),
('Michael Brown', 'michael.brown@company.com', 'East', 'Sales', '2021-06-10', 4.2),
('Emily Davis', 'emily.davis@company.com', 'West', 'Sales', '2022-02-01', 4.6),
('Robert Wilson', 'robert.wilson@company.com', 'North', 'Sales', '2021-09-15', 4.3),
('Jessica Martinez', 'jessica.martinez@company.com', 'South', 'Sales', '2020-11-05', 4.7),
('David Lee', 'david.lee@company.com', 'East', 'Sales', '2022-04-12', 4.1),
('Lisa Anderson', 'lisa.anderson@company.com', 'West', 'Sales', '2021-07-20', 4.4),
('James Taylor', 'james.taylor@company.com', 'North', 'Sales', '2020-05-10', 4.5),
('Patricia Garcia', 'patricia.garcia@company.com', 'South', 'Sales', '2022-01-15', 4.2);

-- ============================================================
-- SAMPLE TRANSACTIONS (Generated from CSV data)
-- ============================================================

-- Insert sample customer data
INSERT INTO Customers (CustomerName, Email, Phone, Region, JoinDate)
VALUES 
('Alice Thompson', 'alice@email.com', '555-0101', 'North', '2022-01-10'),
('Bob Martinez', 'bob@email.com', '555-0102', 'South', '2022-03-15'),
('Carol Johnson', 'carol@email.com', '555-0103', 'East', '2022-06-20'),
('David Wilson', 'david@email.com', '555-0104', 'West', '2021-09-05'),
('Emma Davis', 'emma@email.com', '555-0105', 'North', '2023-02-14'),
('Frank Brown', 'frank@email.com', '555-0106', 'South', '2023-04-22'),
('Grace Lee', 'grace@email.com', '555-0107', 'East', '2023-07-10'),
('Henry Garcia', 'henry@email.com', '555-0108', 'West', '2023-08-18'),
('Iris Zhang', 'iris@email.com', '555-0109', 'North', '2023-10-05'),
('Jack Robinson', 'jack@email.com', '555-0110', 'South', '2023-11-20');

-- Insert sample transactions
INSERT INTO Transactions (TransactionDate, CustomerID, ProductID, Category, Quantity, UnitPrice, TotalSales, Region, SalesPersonID, TransactionStatus)
VALUES 
('2024-01-05', 1001, 1, 'Electronics', 1, 1299.99, 1299.99, 'North', 101, 'Completed'),
('2024-01-08', 1002, 2, 'Electronics', 2, 29.99, 59.98, 'South', 102, 'Completed'),
('2024-01-10', 1003, 4, 'Clothing', 1, 89.99, 89.99, 'East', 103, 'Completed'),
('2024-01-12', 1004, 7, 'Home', 1, 49.99, 49.99, 'West', 104, 'Completed'),
('2024-01-15', 1005, 10, 'Sports', 2, 24.99, 49.98, 'North', 105, 'Completed'),
('2024-01-18', 1006, 3, 'Electronics', 3, 15.99, 47.97, 'South', 106, 'Pending'),
('2024-01-20', 1007, 5, 'Clothing', 1, 39.99, 39.99, 'East', 107, 'Completed'),
('2024-01-22', 1008, 8, 'Home', 1, 129.99, 129.99, 'West', 108, 'Completed'),
('2024-01-25', 1009, 11, 'Sports', 1, 99.99, 99.99, 'North', 109, 'Completed'),
('2024-01-28', 1010, 13, 'Books', 2, 14.99, 29.98, 'South', 110, 'Completed');

-- ============================================================
-- ANALYTICAL QUERIES - TIER 1 (Basic Analytics)
-- ============================================================

-- Query 1: Overall Sales Summary
-- SELECT 
--     COUNT(TransactionID) AS TotalTransactions,
--     SUM(TotalSales) AS TotalRevenue,
--     AVG(TotalSales) AS AvgTransactionValue,
--     COUNT(DISTINCT CustomerID) AS UniqueCustomers,
--     COUNT(DISTINCT SalesPersonID) AS SalesTeamSize
-- FROM Transactions
-- WHERE TransactionStatus = 'Completed'
-- AND YEAR(TransactionDate) = YEAR(GETDATE());

-- Query 2: Monthly Sales Trend
-- SELECT 
--     YEAR(TransactionDate) AS Year,
--     MONTH(TransactionDate) AS Month,
--     SUM(TotalSales) AS MonthlyRevenue,
--     COUNT(TransactionID) AS TransactionCount
-- FROM Transactions
-- WHERE TransactionStatus = 'Completed'
-- GROUP BY YEAR(TransactionDate), MONTH(TransactionDate)
-- ORDER BY Year DESC, Month DESC;

-- Query 3: Sales by Region
-- SELECT 
--     Region,
--     COUNT(TransactionID) AS TransactionCount,
--     SUM(TotalSales) AS RegionalRevenue,
--     AVG(TotalSales) AS AvgSaleValue,
--     COUNT(DISTINCT SalesPersonID) AS SalesTeamSize
-- FROM Transactions
-- WHERE TransactionStatus = 'Completed'
-- GROUP BY Region
-- ORDER BY RegionalRevenue DESC;

-- Query 4: Category Performance
-- SELECT 
--     Category,
--     COUNT(TransactionID) AS TransactionCount,
--     SUM(TotalSales) AS CategoryRevenue,
--     SUM(Quantity) AS UnitsSOld,
--     AVG(UnitPrice) AS AvgPrice
-- FROM Transactions
-- WHERE TransactionStatus = 'Completed'
-- GROUP BY Category
-- ORDER BY CategoryRevenue DESC;

-- ============================================================
-- ANALYTICAL QUERIES - TIER 2 (Intermediate Analytics)
-- ============================================================

-- Query 5: Top Sales Personnel
-- SELECT TOP 10
--     sp.SalesPersonID,
--     sp.PersonName,
--     sp.Region,
--     COUNT(t.TransactionID) AS SalesCount,
--     SUM(t.TotalSales) AS TotalRevenue,
--     AVG(t.TotalSales) AS AvgSaleValue
-- FROM Transactions t
-- INNER JOIN SalesPersonnel sp ON t.SalesPersonID = sp.SalesPersonID
-- WHERE t.TransactionStatus = 'Completed'
-- GROUP BY sp.SalesPersonID, sp.PersonName, sp.Region
-- ORDER BY TotalRevenue DESC;

-- Query 6: Customer Segmentation (RFM Analysis)
-- SELECT 
--     c.CustomerID,
--     c.CustomerName,
--     COUNT(DISTINCT t.TransactionID) AS PurchaseFrequency,
--     SUM(t.TotalSales) AS LifetimeValue,
--     MAX(t.TransactionDate) AS LastPurchaseDate,
--     DATEDIFF(DAY, MAX(t.TransactionDate), GETDATE()) AS DaysSinceLastPurchase,
--     CASE 
--         WHEN SUM(t.TotalSales) > 5000 THEN 'VIP'
--         WHEN SUM(t.TotalSales) > 2000 THEN 'Regular'
--         WHEN COUNT(DISTINCT t.TransactionID) = 1 THEN 'New'
--         ELSE 'At-Risk'
--     END AS CustomerSegment
-- FROM Customers c
-- LEFT JOIN Transactions t ON c.CustomerID = t.CustomerID AND t.TransactionStatus = 'Completed'
-- GROUP BY c.CustomerID, c.CustomerName
-- ORDER BY LifetimeValue DESC;

-- Query 7: Product Performance
-- SELECT 
--     p.ProductID,
--     p.ProductName,
--     p.Category,
--     COUNT(t.TransactionID) AS TimesSold,
--     SUM(t.Quantity) AS UnitsSOld,
--     SUM(t.TotalSales) AS ProductRevenue,
--     AVG(t.UnitPrice) AS AvgSellingPrice
-- FROM Products p
-- LEFT JOIN Transactions t ON p.ProductID = t.ProductID AND t.TransactionStatus = 'Completed'
-- GROUP BY p.ProductID, p.ProductName, p.Category
-- ORDER BY ProductRevenue DESC;

-- ============================================================
-- ANALYTICAL QUERIES - TIER 3 (Advanced Analytics)
-- ============================================================

-- Query 8: Growth Analysis (YoY & MoM)
-- SELECT 
--     YEAR(TransactionDate) AS Year,
--     MONTH(TransactionDate) AS Month,
--     Region,
--     SUM(TotalSales) AS MonthlyRevenue,
--     LAG(SUM(TotalSales)) OVER (PARTITION BY Region ORDER BY YEAR(TransactionDate), MONTH(TransactionDate)) AS PreviousMonthRevenue
-- FROM Transactions
-- WHERE TransactionStatus = 'Completed'
-- GROUP BY YEAR(TransactionDate), MONTH(TransactionDate), Region
-- ORDER BY Year DESC, Month DESC;

-- Query 9: Data Quality Validation
-- SELECT 
--     'Missing CustomerID' AS IssueType,
--     COUNT(*) AS IssueCount
-- FROM Transactions
-- WHERE CustomerID IS NULL
-- UNION ALL
-- SELECT 
--     'Price Mismatch' AS IssueType,
--     COUNT(*) AS IssueCount
-- FROM Transactions
-- WHERE TotalSales != (Quantity * UnitPrice)
-- UNION ALL
-- SELECT 
--     'Invalid Date' AS IssueType,
--     COUNT(*) AS IssueCount
-- FROM Transactions
-- WHERE TransactionDate < '2023-01-01' OR TransactionDate > GETDATE();

-- ============================================================
-- VIEWS FOR REPORTING (Power BI & Tableau)
-- ============================================================

-- Create view for Executive Summary
CREATE VIEW vw_ExecutiveSummary AS
SELECT 
    COUNT(TransactionID) AS TotalTransactions,
    SUM(TotalSales) AS TotalRevenue,
    AVG(TotalSales) AS AvgTransaction,
    COUNT(DISTINCT CustomerID) AS TotalCustomers,
    YEAR(GETDATE()) AS CurrentYear
FROM Transactions
WHERE TransactionStatus = 'Completed';

-- Create view for Regional Performance
CREATE VIEW vw_RegionalPerformance AS
SELECT 
    Region,
    YEAR(TransactionDate) AS Year,
    MONTH(TransactionDate) AS Month,
    COUNT(TransactionID) AS TransactionCount,
    SUM(TotalSales) AS Revenue,
    AVG(TotalSales) AS AvgSaleValue
FROM Transactions
WHERE TransactionStatus = 'Completed'
GROUP BY Region, YEAR(TransactionDate), MONTH(TransactionDate);

-- ============================================================
-- STORED PROCEDURES FOR ETL OPERATIONS
-- ============================================================

-- Procedure to refresh customer lifetime values
CREATE PROCEDURE sp_RefreshCustomerMetrics
AS
BEGIN
    UPDATE Customers
    SET LifetimeValue = (
        SELECT SUM(TotalSales)
        FROM Transactions
        WHERE Customers.CustomerID = Transactions.CustomerID
        AND TransactionStatus = 'Completed'
    )
END;

-- ============================================================
-- END OF SQL IMPLEMENTATION SCRIPT
-- ============================================================

```

## Usage Instructions:

1. **Execute in SQL Server Management Studio (SSMS)**
   - Connect to your SQL Server instance
   - Create new query
   - Copy and paste this script
   - Execute (F5)

2. **Verify Installation**
   - Check: `SELECT * FROM Products;`
   - Check: `SELECT * FROM Transactions;`
   - Check: `SELECT * FROM Customers;`

3. **Import Your Data (CSV)**
   - Replace sample data with your actual CSV file
   - Use: `BULK INSERT Transactions FROM 'path/to/retail_sales_data.csv'`

4. **Test Queries**
   - Uncomment any query section (remove `--`)
   - Execute to verify database is working

5. **Connect to Power BI/Tableau**
   - Server: Your SQL Server name
   - Database: RetailSalesDB
   - Tables: Use Transactions, Customers, Products, SalesPersonnel

