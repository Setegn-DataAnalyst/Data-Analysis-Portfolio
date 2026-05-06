import pandas as pd
import numpy as np

def create_dirty_data():
    data = {
        'ProductID': range(101, 111),
        'ProductName': [' Laptop', 'smartphone ', 'TABLET', 'Laptop', 'Monitor', ' Mouse', 'Keyboard', 'Laptop', 'Tablet', 'Monitor'],
        'Price': [1200, 800, np.nan, 1200, 300, 25, 50, 1200, 450, 30000], # 30000 is an outlier
        'Stock': [15, np.nan, 20, 15, 10, 100, 85, 15, 20, 5],
        'LastUpdated': ['2026-01-01', '01/05/2026', '2026-02-10', '2026-01-01', '2026-03-15', '2026-04-01', '2026-04-05', '2026-01-01', '2026-02-10', '2026-05-20']
    }
    df = pd.DataFrame(data)
    df.to_csv('raw_inventory_data.csv', index=False)
    print("Messy data 'raw_inventory_data.csv' created.")

if __name__ == "__main__":
    create_dirty_data()