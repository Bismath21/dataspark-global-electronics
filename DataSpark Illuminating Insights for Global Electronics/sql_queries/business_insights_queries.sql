-- DataSpark: Global Electronics Business Insights SQL Queries
-- 10 Key Business Questions Answered Through SQL

-- 1. Top 10 customers by total purchase amount
SELECT 
    c.CustomerKey,
    c.Name,
    c.Country,
    SUM(s.Quantity * s.Unit_Price_USD) as Total_Purchase_Amount,
    COUNT(DISTINCT s.Order_Number) as Total_Orders
FROM customers c
JOIN sales s ON c.CustomerKey = s.CustomerKey
GROUP BY c.CustomerKey, c.Name, c.Country
ORDER BY Total_Purchase_Amount DESC
LIMIT 10;

-- 2. Monthly sales trend analysis
SELECT 
    DATE_FORMAT(Order_Date, '%Y-%m') as Month,
    SUM(Quantity * Unit_Price_USD) as Monthly_Revenue,
    COUNT(DISTINCT Order_Number) as Monthly_Orders,
    AVG(Quantity * Unit_Price_USD) as Avg_Order_Value
FROM sales
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Month;

-- 3. Product performance analysis - Top and Bottom performers
SELECT 
    p.ProductKey,
    p.Product_Name,
    p.Category,
    p.Subcategory,
    SUM(s.Quantity) as Total_Quantity_Sold,
    SUM(s.Quantity * s.Unit_Price_USD) as Total_Revenue,
    AVG(p.Unit_Price_USD - p.Unit_Cost_USD) as Avg_Profit_Per_Unit
FROM products p
JOIN sales s ON p.ProductKey = s.ProductKey
GROUP BY p.ProductKey, p.Product_Name, p.Category, p.Subcategory
ORDER BY Total_Revenue DESC;

-- 4. Store performance by region
SELECT 
    st.Country,
    st.State,
    COUNT(DISTINCT st.StoreKey) as Number_of_Stores,
    SUM(s.Quantity * s.Unit_Price_USD) as Total_Store_Revenue,
    AVG(st.Square_Meters) as Avg_Store_Size
FROM stores st
JOIN sales s ON st.StoreKey = s.StoreKey
GROUP BY st.Country, st.State
ORDER BY Total_Store_Revenue DESC;

-- 5. Customer segmentation by purchase behavior
SELECT 
    CASE 
        WHEN Total_Purchase >= 10000 THEN 'High Value'
        WHEN Total_Purchase >= 5000 THEN 'Medium Value'
        ELSE 'Low Value'
    END as Customer_Segment,
    COUNT(*) as Customer_Count,
    AVG(Total_Purchase) as Avg_Purchase_Amount,
    AVG(Order_Count) as Avg_Orders_Per_Customer
FROM (
    SELECT 
        c.CustomerKey,
        SUM(s.Quantity * s.Unit_Price_USD) as Total_Purchase,
        COUNT(DISTINCT s.Order_Number) as Order_Count
    FROM customers c
    JOIN sales s ON c.CustomerKey = s.CustomerKey
    GROUP BY c.CustomerKey
) customer_summary
GROUP BY Customer_Segment;

-- 6. Seasonal sales analysis
SELECT 
    QUARTER(Order_Date) as Quarter,
    YEAR(Order_Date) as Year,
    SUM(Quantity * Unit_Price_USD) as Quarterly_Revenue,
    COUNT(DISTINCT Order_Number) as Quarterly_Orders
FROM sales
GROUP BY YEAR(Order_Date), QUARTER(Order_Date)
ORDER BY Year, Quarter;

-- 7. Product category profitability analysis
SELECT 
    p.Category,
    COUNT(DISTINCT p.ProductKey) as Product_Count,
    SUM(s.Quantity * s.Unit_Price_USD) as Category_Revenue,
    AVG(p.Unit_Price_USD - p.Unit_Cost_USD) as Avg_Profit_Margin,
    SUM(s.Quantity) as Total_Units_Sold
FROM products p
JOIN sales s ON p.ProductKey = s.ProductKey
GROUP BY p.Category
ORDER BY Category_Revenue DESC;

-- 8. Customer demographics and purchasing patterns
SELECT 
    c.Gender,
    c.Country,
    COUNT(*) as Customer_Count,
    AVG(YEAR(CURDATE()) - YEAR(c.Birthday)) as Avg_Age,
    AVG(purchase_summary.Total_Purchase) as Avg_Purchase_Amount,
    AVG(purchase_summary.Order_Count) as Avg_Orders
FROM customers c
JOIN (
    SELECT 
        CustomerKey,
        SUM(Quantity * Unit_Price_USD) as Total_Purchase,
        COUNT(DISTINCT Order_Number) as Order_Count
    FROM sales
    GROUP BY CustomerKey
) purchase_summary ON c.CustomerKey = purchase_summary.CustomerKey
GROUP BY c.Gender, c.Country
HAVING Customer_Count >= 10
ORDER BY Avg_Purchase_Amount DESC;

-- 9. Currency impact analysis on sales
SELECT 
    s.Currency_Code,
    COUNT(DISTINCT s.Order_Number) as Order_Count,
    SUM(s.Quantity * s.Unit_Price_USD) as Revenue_USD,
    AVG(er.Exchange_Rate) as Avg_Exchange_Rate,
    SUM(s.Quantity) as Total_Quantity
FROM sales s
LEFT JOIN exchange_rates er ON s.Currency_Code = er.Currency AND DATE(s.Order_Date) = DATE(er.Date)
GROUP BY s.Currency_Code
ORDER BY Revenue_USD DESC;

-- 10. Store efficiency analysis (Revenue per square meter)
SELECT 
    st.StoreKey,
    st.Country,
    st.State,
    st.Square_Meters,
    SUM(s.Quantity * s.Unit_Price_USD) as Total_Revenue,
    CASE 
        WHEN st.Square_Meters > 0 THEN SUM(s.Quantity * s.Unit_Price_USD) / st.Square_Meters
        ELSE 0
    END as Revenue_Per_SqMeter,
    COUNT(DISTINCT s.Order_Number) as Total_Orders,
    DATEDIFF(CURDATE(), st.Open_Date) as Days_Operating
FROM stores st
JOIN sales s ON st.StoreKey = s.StoreKey
GROUP BY st.StoreKey, st.Country, st.State, st.Square_Meters, st.Open_Date
ORDER BY Revenue_Per_SqMeter DESC;