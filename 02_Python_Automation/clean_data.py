import pandas as pd

def automated_cleaning_pipeline(input_file, output_file):
    # 1. Load Data
    df = pd.read_csv(input_file)
    
    # 2. String Cleaning (Remove spaces and fix casing)
    df['ProductName'] = df['ProductName'].str.strip().str.capitalize()
    
    # 3. Handle Duplicates
    df.drop_duplicates(inplace=True)
    
    # 4. Handle Missing Values
    # Fill missing price with the median and stock with 0
    df['Price'] = df['Price'].fillna(df['Price'].median())
    df['Stock'] = df['Stock'].fillna(0)
    
    # 5. Fix Date Formats
    df['LastUpdated'] = pd.to_datetime(df['LastUpdated'], errors='coerce')
    
    # 6. Outlier Handling (Simple logic for demonstration)
    # If price is suspiciously high (e.g., > 10,000), we cap it or flag it
    df.loc[df['Price'] > 10000, 'Price'] = df['Price'].median()

    # 7. Save Clean Data
    df.to_csv(output_file, index=False)
    print(f"Success! Cleaned data saved to {output_file}")
    return df

if __name__ == "__main__":
    cleaned_df = automated_cleaning_pipeline('raw_inventory_data.csv', 'cleaned_inventory_report.csv')
    print("\n--- Sample of Cleaned Data ---")
    print(cleaned_df.head())