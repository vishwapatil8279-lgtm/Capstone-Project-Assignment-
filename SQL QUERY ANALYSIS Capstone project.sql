CREATE DATABASE salesanalytics;

USE salesanalytics;

SELECT * FROM Customers;

SELECT * FROM Orders;

SELECT COUNT(*) FROM Customers;

SELECT COUNT(*) FROM Orders;

--The JOIN Query:

SELECT
    c.CustomerID,
    c.CustomerName,
    c.Region,
    o.OrderID,
    o.Category,
    o.Sales,
    o.Profit
FROM Customers c
INNER JOIN Orders o
ON c.CustomerID = o.CustomerID;

--GROUP BY Query:

SELECT
    c.Region,
    SUM(o.Sales) AS TotalSales
FROM Customers c
JOIN Orders o
ON c.CustomerID = o.CustomerID
GROUP BY c.Region;

--HAVING Query:

SELECT
    c.Region,
    SUM(o.Sales) AS TotalSales
FROM Customers c
JOIN Orders o
ON c.CustomerID = o.CustomerID
GROUP BY c.Region
HAVING SUM(o.Sales) > 50000;

--CASE WHEN QUERY:

SELECT
    OrderID,
    Sales,
    Profit,
    CASE
        WHEN Profit > 500 THEN 'High Profit'
        WHEN Profit >=100 THEN 'Medium Profit'
        ELSE 'Low Profit'
    END AS ProfitCategory
FROM Orders;

--SUBQUERY:

SELECT
    OrderID,
    Sales
FROM Orders
WHERE Sales >
(
    SELECT AVG(Sales)
    FROM Orders
);

--CTE (Common Table Expression):

WITH CustomerSales AS
(
    SELECT
        CustomerID,
        SUM(Sales) AS TotalSales
    FROM Orders
    GROUP BY CustomerID
)
SELECT *
FROM CustomerSales;

--Window Function (ROW_NUMBER):

SELECT
    OrderID,
    Sales,
    ROW_NUMBER() OVER(ORDER BY Sales DESC) AS RowNum
FROM Orders;

--Window Function (RANK):

SELECT
    CustomerID,
    SUM(Profit) AS TotalProfit,
    RANK() OVER(ORDER BY SUM(Profit) DESC) AS ProfitRank
FROM Orders
GROUP BY CustomerID;

--Running Total:

SELECT
    OrderDate,
    Sales,
    SUM(Sales) OVER(ORDER BY OrderDate) AS RunningSales
FROM Orders;