CREATE DATABASE retailpulse;
USE retailpulse;

CREATE TABLE retail_data (
    Row_ID INT,
    Order_ID VARCHAR(50),
    Order_Date DATE,
    Ship_Date DATE,
    Ship_Mode VARCHAR(50),
    Customer_ID VARCHAR(50),
    Customer_Name VARCHAR(100),
    Segment VARCHAR(50),
    Country VARCHAR(50),
    City VARCHAR(50),
    State VARCHAR(50),
    Postal_Code INT,
    Region VARCHAR(50),
    Product_ID VARCHAR(100),
    Category VARCHAR(50),
    Sub_Category VARCHAR(50),
    Product_Name VARCHAR(255),
    Sales FLOAT,
    Quantity INT,
    Discount FLOAT,
    Profit FLOAT
);

SELECT * FROM retail_data;
DROP TABLE retail_data;

SELECT SUM(Sales) AS Total_Sales
FROM retail_data;

#total profit
SELECT SUM(Profit) AS Total_Profit
FROM retail_data;

#sales by region
SELECT Region,
       SUM(Sales) AS Region_Sales
FROM retail_data
GROUP BY Region
ORDER BY Region_Sales DESC;

#profit by category
SELECT Category,
       SUM(Profit) AS Total_Profit
FROM retail_data
GROUP BY Category
ORDER BY Total_Profit DESC;