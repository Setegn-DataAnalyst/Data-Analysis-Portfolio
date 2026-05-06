import sqlite3
import pandas as pd

def run_analysis():
    conn = sqlite3.connect('ecommerce_analytics.db')
    
    print("--- 1. Top 5 High-Value Customers (Retention Analysis) ---")
    query1 = """
    SELECT c.Name, COUNT(o.OrderID) as TotalOrders, SUM(o.TotalAmount) as LifeTimeValue
    FROM Customers c
    JOIN Orders o ON c.CustomerID = o.CustomerID
    GROUP BY c.CustomerID
    ORDER BY LifeTimeValue DESC
    LIMIT 5;
    """
    df1 = pd.read_sql_query(query1, conn)
    print(df1, "\n")

    print("--- 2. Daily Sales Trend (Time Series Analysis) ---")
    query2 = """
    SELECT OrderDate, SUM(TotalAmount) as DailyRevenue
    FROM Orders
    GROUP BY OrderDate
    ORDER BY OrderDate ASC;
    """
    df2 = pd.read_sql_query(query2, conn)
    print(df2.head(10)) # Showing first 10 days

    conn.close()

if __name__ == "__main__":
    run_analysis()