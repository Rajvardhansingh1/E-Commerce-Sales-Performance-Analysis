use sales_analysis;
SELECT 
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    SUM(TotalPrice) AS TotalRevenue,
    COUNT(DISTINCT CustomerID) AS UniqueCustomers
FROM sales_analysis.retail;


SELECT 
  DATE_FORMAT(InvoiceDate, '%Y-%m') AS Month,
  SUM(TotalPrice) AS Revenue
FROM sales_analysis.retail
GROUP BY DATE_FORMAT(InvoiceDate, '%Y-%m')
ORDER BY Month;

SELECT 
    Description,
    SUM(Quantity) AS UnitsSold,
    SUM(TotalPrice) AS Revenue
FROM retail
GROUP BY Description
ORDER BY Revenue DESC
LIMIT 10;


SELECT 
    Country,
    SUM(TotalPrice) AS Revenue
FROM sales_analysis.retail
GROUP BY Country
ORDER BY Revenue DESC
LIMIT 10;


SELECT 
    Description,
    COUNT(*) AS ReturnCount,
    SUM(TotalPrice) AS ReturnValue
FROM sales_analysis.retail
WHERE Quantity < 0
GROUP BY Description
ORDER BY ReturnCount DESC
LIMIT 10;


SELECT 
    CustomerID,
    SUM(TotalPrice) AS CustomerValue
FROM sales_analysis.retail
GROUP BY CustomerID
ORDER BY CustomerValue DESC
LIMIT 10;