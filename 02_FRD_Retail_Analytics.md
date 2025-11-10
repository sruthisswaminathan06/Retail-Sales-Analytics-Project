# Functional Requirements Document (FRD)
## Retail Sales Analytics Dashboard Project

---

## Document Metadata
- **Project Name:** Retail Sales Analytics Dashboard
- **Document Type:** Functional Requirements Document (FRD)
- **Version:** 1.0
- **Date Created:** November 2025
- **Prepared By:** Sruthi Swaminathan
- **Status:** Approved

---

## 1. Introduction

### 1.1 Purpose
This document defines the functional requirements for the Retail Sales Analytics Dashboard project, detailing how business requirements will be implemented through specific system functionalities, data structures, and user interfaces.

### 1.2 Scope
- Database design and SQL implementation
- Power BI dashboard development
- Tableau dashboard development
- Business process diagrams (MS Visio)
- SQL queries for analytics and validation

### 1.3 Intended Audience
- Development team
- Business analysts
- Database administrators
- Stakeholders and end-users

---

## 2. System Architecture Overview

### 2.1 Architecture Components

```
Data Source (CSV/Excel)
    ↓
SQL Server Database
    ↓
Data Warehouse Layer
    ↓
├─→ Power BI (Executive Dashboard)
├─→ Tableau (Operational Dashboard)
└─→ SQL Queries (Ad-hoc Analysis)
```

### 2.2 Technology Stack
- **Database:** Microsoft SQL Server 2019+
- **BI Tools:** Power BI Desktop & Service, Tableau Desktop
- **Diagramming:** Microsoft Visio 2021+
- **Development:** T-SQL, DAX, Tableau Calculated Fields

---

## 3. Database Specification

### 3.1 Database Name
`RetailSalesDB`

### 3.2 Table Definitions

#### Table 1: Transactions
```sql
CREATE TABLE Transactions (
    TransactionID INT PRIMARY KEY,
    Date DATETIME NOT NULL,
    CustomerID INT NOT NULL,
    ProductID INT NOT NULL,
    Category NVARCHAR(50),
    Quantity INT,
    UnitPrice DECIMAL(10,2),
    TotalSales DECIMAL(10,2),
    Region NVARCHAR(50),
    SalesPersonID INT,
    Status NVARCHAR(20)
)
```

#### Table 2: Customers (Dimension)
```sql
CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY,
    CustomerName NVARCHAR(100),
    Email NVARCHAR(100),
    Region NVARCHAR(50),
    JoinDate DATETIME,
    LifetimeValue DECIMAL(12,2)
)
```

#### Table 3: Products (Dimension)
```sql
CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName NVARCHAR(150),
    Category NVARCHAR(50),
    UnitPrice DECIMAL(10,2),
    StockLevel INT,
    ReorderLevel INT
)
```

#### Table 4: SalesPersonnel (Dimension)
```sql
CREATE TABLE SalesPersonnel (
    SalesPersonID INT PRIMARY KEY,
    PersonName NVARCHAR(100),
    Region NVARCHAR(50),
    Department NVARCHAR(50),
    HireDate DATETIME,
    ManagerID INT
)
```

### 3.3 Data Relationships
- Transactions → Customers (One-to-Many)
- Transactions → Products (One-to-Many)
- Transactions → SalesPersonnel (One-to-Many)
- Products → Product Categories (One-to-Many)

---

## 4. Functional Requirements

### FR1: Executive Sales Dashboard (Power BI)

#### FR1.1 Overview Metrics
**Description:** Display high-level KPIs on dashboard home page
**Functionality:**
- Total Revenue YTD
- Total Transactions YTD
- Average Transaction Value
- Growth Rate vs Previous Year
- Top performing region
- Top performing product category

**Technical Specification:**
- Card visuals for KPIs
- Data source: Transactions table
- Refresh frequency: Daily
- Time zone: UTC

**Acceptance Criteria:**
- ✓ All KPIs calculate correctly
- ✓ Page loads within 3 seconds
- ✓ Visuals update automatically

#### FR1.2 Sales Trend Analysis
**Description:** Visualize sales trends over time
**Functionality:**
- Line chart: Monthly sales trend (24 months)
- Bar chart: Quarterly comparison
- Toggle between revenue and quantity
- Drill-down capability by region

**Technical Specification:**
- Use date hierarchy for grouping
- Dynamic axis scaling
- Interactive filtering

#### FR1.3 Regional Performance Matrix
**Description:** Compare performance across regions
**Functionality:**
- Table showing: Region, Revenue, Transaction Count, Avg Transaction Value
- Conditional formatting for top/bottom performers
- Sorting capability
- Region-wise growth rate

**Technical Specification:**
- Matrix visual from Transactions table
- Grouped by Region dimension
- Conditional formatting rules

#### FR1.4 Category Analysis
**Description:** Analyze sales by product category
**Functionality:**
- Pie chart: Category revenue distribution
- Donut chart: Category transaction count
- Top 10 products in each category
- Category profitability analysis

**Technical Specification:**
- Categorized by product category field
- Rank-based visualization
- Interactive slicers

### FR2: Operational Analytics Dashboard (Tableau)

#### FR2.1 Daily Sales Monitoring
**Description:** Real-time view of daily sales performance
**Functionality:**
- Daily sales target vs actual
- Sales by hour
- Transaction status breakdown (Completed/Pending/Cancelled)
- Daily alerts for underperformance

**Technical Specification:**
- Updated hourly
- Real-time data connection
- Automated notifications

#### FR2.2 Sales Team Performance
**Description:** Individual salesperson performance tracking
**Functionality:**
- Sales leaderboard (top 10 performers)
- Individual salesperson dashboards
- Performance vs target
- Commission calculations
- Territory performance map

**Technical Specification:**
- SalesPersonID-based filtering
- Regional mapping visualization
- Calculated fields for commission

#### FR2.3 Customer Segmentation
**Description:** Analyze customer purchasing behavior
**Functionality:**
- Customer segments: VIP, Regular, New, At-Risk
- Repeat purchase analysis
- Customer lifetime value distribution
- Purchase frequency distribution
- Churn risk identification

**Technical Specification:**
- RFM (Recency, Frequency, Monetary) analysis
- Clustering visualization
- Interactive segmentation

#### FR2.4 Product Performance
**Description:** Detailed product-level analytics
**Functionality:**
- Product sales ranking
- Product category performance
- Fast-moving vs slow-moving products
- Stock level vs sales correlation
- Product profitability analysis

**Technical Specification:**
- Product dimension integration
- Inventory data correlation
- Performance ranking

### FR3: SQL Analytical Queries

#### FR3.1 Sales Performance Queries
**Query 1:** Monthly Revenue Report
```sql
SELECT 
    MONTH(Date) AS Month,
    YEAR(Date) AS Year,
    Region,
    Category,
    SUM(TotalSales) AS Revenue,
    COUNT(TransactionID) AS TransactionCount,
    AVG(TotalSales) AS AvgTransactionValue
FROM Transactions
WHERE Status = 'Completed'
GROUP BY YEAR(Date), MONTH(Date), Region, Category
ORDER BY Year DESC, Month DESC
```

**Query 2:** Top Performers
```sql
SELECT TOP 10
    SalesPersonID,
    COUNT(TransactionID) AS SalesCount,
    SUM(TotalSales) AS TotalRevenue,
    AVG(TotalSales) AS AvgSaleValue
FROM Transactions
WHERE Status = 'Completed'
GROUP BY SalesPersonID
ORDER BY TotalRevenue DESC
```

**Query 3:** Customer Analysis
```sql
SELECT 
    c.CustomerID,
    COUNT(DISTINCT t.TransactionID) AS PurchaseFrequency,
    SUM(t.TotalSales) AS LifetimeValue,
    MAX(t.Date) AS LastPurchaseDate,
    MIN(t.Date) AS FirstPurchaseDate
FROM Customers c
LEFT JOIN Transactions t ON c.CustomerID = t.CustomerID
GROUP BY c.CustomerID
```

#### FR3.2 Data Validation Queries
```sql
-- Validate transaction counts
SELECT 
    Category,
    COUNT(*) AS TransactionCount,
    SUM(TotalSales) AS TotalRevenue
FROM Transactions
GROUP BY Category

-- Check for data anomalies
SELECT 
    TransactionID,
    TotalSales,
    Quantity,
    UnitPrice
FROM Transactions
WHERE TotalSales != (Quantity * UnitPrice)
```

---

## 5. User Interface Requirements

### 5.1 Power BI Dashboard Layout
- **Page 1:** Executive Summary (4 KPI cards + 2 trend charts)
- **Page 2:** Regional Analysis (Map + performance table)
- **Page 3:** Category Analysis (Donut + bar charts)
- **Page 4:** Detailed Data Explorer (Matrix with drill-down)

### 5.2 Tableau Dashboard Layout
- **Sheet 1:** Sales Performance (Line chart + KPIs)
- **Sheet 2:** Team Performance (Leaderboard + map)
- **Sheet 3:** Customer Analytics (Segmentation + RFM)
- **Sheet 4:** Product Analysis (Ranking + scatter plot)

### 5.3 Navigation Requirements
- Breadcrumb navigation for drill-down
- Back button functionality
- Bookmarks for saved views
- Export to PDF capability

---

## 6. Data Quality Requirements

### 6.1 Data Validation Rules
- Transaction dates must be between 2023-01-01 and 2024-12-31
- Quantity must be positive integer
- Unit price must be positive decimal
- Region must be from predefined list
- Customer ID must exist in Customers table

### 6.2 Data Reconciliation
- Monthly reconciliation with source systems
- Data quality scorecard maintained
- Error logs captured and monitored
- Data completeness: 100%

---

## 7. Performance Requirements

### 7.1 Dashboard Performance
- Page load time: < 3 seconds
- Slicer response time: < 2 seconds
- Drill-down navigation: < 1 second
- Data refresh: Daily at 06:00 AM

### 7.2 Database Performance
- Query response time: < 5 seconds
- Concurrent users supported: 20+
- Data backup frequency: Daily
- Data retention period: 3 years

---

## 8. Security Requirements

### 8.1 Access Control
- Role-based access control (RBAC)
- Managers can view team data
- Employees can view own data
- Executives have full visibility

### 8.2 Data Confidentiality
- No PII in reports
- Encrypted data transmission
- Audit logs maintained
- SOC 2 compliance required

---

## 9. Reporting Requirements

### 9.1 Standard Reports
- Daily sales report
- Weekly performance report
- Monthly business review
- Quarterly trend analysis
- Annual performance summary

### 9.2 Ad-hoc Reporting
- Custom date range queries
- Region-specific reports
- Product category deep-dives
- Salesperson performance profiles

---

## 10. MS Visio Diagrams Specification

### 10.1 Business Process Diagram
**Scope:** Sales order processing workflow
**Components:**
- Order receipt
- Inventory check
- Order fulfillment
- Payment processing
- Delivery & confirmation

### 10.2 Use Case Diagram
**Actors:**
- Sales Manager
- Sales Representative
- Customer
- System Administrator

**Use Cases:**
- View Sales Dashboard
- Generate Report
- Manage Customer Data
- Track Inventory

### 10.3 Activity Diagram
**Focus:** Data processing workflow from transaction to dashboard

---

## 11. Deployment & Support

### 11.1 Deployment Schedule
- Database deployment: Week 3
- Power BI deployment: Week 5
- Tableau deployment: Week 6
- Production go-live: Week 8

### 11.2 Training & Documentation
- User training: 2 sessions (2 hours each)
- Administrator manual
- User guide & FAQ document
- Video tutorials (optional)

---

## 12. Acceptance Criteria

- ✓ All SQL tables created with correct schema
- ✓ Data loaded successfully (1000+ records)
- ✓ Power BI dashboard fully functional
- ✓ Tableau dashboard fully functional
- ✓ All queries return correct results
- ✓ MS Visio diagrams completed
- ✓ Documentation complete
- ✓ User training completed
- ✓ UAT passed by stakeholders



---

## 13. Change Log

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Nov 2025 | Sruthi Swaminathan | Initial FRD |

