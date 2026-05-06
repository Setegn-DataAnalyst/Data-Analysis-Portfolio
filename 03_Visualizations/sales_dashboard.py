import pandas as pd
import matplotlib.pyplot as plt

def generate_dashboard(input_file):
    # 1. Load the cleaned data
    df = pd.read_csv(input_file)
    
    # 2. Calculate Business Insights
    # Total Inventory Value per Product
    df['InventoryValue'] = df['Price'] * df['Stock']
    
    # 3. Create a Multi-Panel Visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle('Inventory & Sales Analysis Dashboard 2026', fontsize=16, fontweight='bold')

    # Chart 1: Stock Levels per Product (Bar Chart)
    ax1.bar(df['ProductName'], df['Stock'], color='teal')
    ax1.set_title('Stock Levels by Product')
    ax1.set_xlabel('Product Name')
    ax1.set_ylabel('Quantity in Stock')
    ax1.tick_params(axis='x', rotation=45)

    # Chart 2: Inventory Value Distribution (Pie Chart)
    ax2.pie(df['InventoryValue'], labels=df['ProductName'], autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
    ax2.set_title('Inventory Value Distribution (%)')

    # 4. Save the Dashboard as an Image for the Portfolio
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig('business_dashboard_report.png')
    print("Dashboard generated and saved as 'business_dashboard_report.png'")
    
    # 5. Display the Dashboard
    plt.show()

if __name__ == "__main__":
    generate_dashboard('02_Python_Automation/cleaned_inventory_report.csv')