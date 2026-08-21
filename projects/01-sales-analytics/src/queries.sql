-- Total Revenue
SELECT SUM(Sales) AS Total_Revenue FROM sales;

-- Top 5 Products by Revenue
SELECT Product_Name, SUM(Sales) AS Total_Sales 
FROM sales 
GROUP BY Product_Name 
ORDER BY Total_Sales DESC 
LIMIT 5;

-- Regional Sales Performance
SELECT Region, SUM(Sales) AS Total_Sales, SUM(Quantity) AS Total_Units 
FROM sales 
GROUP BY Region 
ORDER BY Total_Sales DESC;