import sqlite3
import random
from datetime import datetime, timedelta

def setup_portfolio_db():
    conn = sqlite3.connect('ecommerce_analytics.db')
    cursor = conn.cursor()

    # Create Tables
    cursor.execute('''CREATE TABLE IF NOT EXISTS Customers 
                      (CustomerID INTEGER PRIMARY KEY, Name TEXT, JoinDate DATE)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS Orders 
                      (OrderID INTEGER PRIMARY KEY, CustomerID INTEGER, 
                       OrderDate DATE, TotalAmount REAL)''')

    # Generate 1,000 rows of synthetic raw data
    names = ['John Doe', 'Alice Smith', 'Bob Johnson', 'Emma Wilson', 'Michael Brown']
    
    # Insert Customers
    for i in range(1, 101):
        join_date = datetime.now() - timedelta(days=random.randint(1, 365))
        cursor.execute("INSERT INTO Customers VALUES (?, ?, ?)", 
                       (i, random.choice(names) + str(i), join_date.date()))

    # Insert 1,000 Orders
    for i in range(1, 1001):
        order_date = datetime.now() - timedelta(days=random.randint(1, 30))
        cust_id = random.randint(1, 100)
        amount = round(random.uniform(20.0, 500.0), 2)
        cursor.execute("INSERT INTO Orders (CustomerID, OrderDate, TotalAmount) VALUES (?, ?, ?)", 
                       (cust_id, order_date.date(), amount))

    conn.commit()
    print("Database 'ecommerce_analytics.db' created with 1,000 records successfully.")
    conn.close()

if __name__ == "__main__":
    setup_portfolio_db()