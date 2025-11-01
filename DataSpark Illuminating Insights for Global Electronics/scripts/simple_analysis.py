import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_sample_data():
    """Create sample data for testing if no real data is available"""
    
    # Sample customers data
    customers = pd.DataFrame({
        'CustomerKey': range(1, 101),
        'Gender': np.random.choice(['Male', 'Female'], 100),
        'Name': [f'Customer_{i}' for i in range(1, 101)],
        'Country': np.random.choice(['USA', 'Canada', 'UK', 'Germany', 'France'], 100),
        'Age': np.random.randint(18, 80, 100)
    })
    
    # Sample products data
    products = pd.DataFrame({
        'ProductKey': range(1, 51),
        'Product_Name': [f'Product_{i}' for i in range(1, 51)],
        'Category': np.random.choice(['Electronics', 'Computers', 'Audio', 'Gaming'], 50),
        'Unit_Cost_USD': np.random.uniform(50, 500, 50),
        'Unit_Price_USD': np.random.uniform(100, 800, 50)
    })
    
    # Sample sales data
    sales = pd.DataFrame({
        'Order_Number': [f'ORD_{i}' for i in range(1, 201)],
        'CustomerKey': np.random.choice(range(1, 101), 200),
        'ProductKey': np.random.choice(range(1, 51), 200),
        'Quantity': np.random.randint(1, 5, 200),
        'Order_Date': pd.date_range('2023-01-01', periods=200, freq='D')[:200]
    })
    
    return customers, products, sales

def analyze_data():
    """Perform basic analysis"""
    
    print("DataSpark: Global Electronics Analysis")
    print("=" * 50)
    
    # Check if data files exist
    data_path = "data/raw"
    if not os.path.exists(data_path):
        os.makedirs(data_path, exist_ok=True)
        os.makedirs("data/processed", exist_ok=True)
        os.makedirs("visualizations", exist_ok=True)
    
    try:
        # Try to load real data
        customers = pd.read_csv(f"{data_path}/customers.csv")
        products = pd.read_csv(f"{data_path}/products.csv")
        sales = pd.read_csv(f"{data_path}/sales.csv")
        print("Real data loaded successfully!")
    except:
        # Use sample data
        customers, products, sales = create_sample_data()
        print("Using sample data for demonstration")
    
    # Basic analysis
    print(f"\nDataset Overview:")
    print(f"- Customers: {len(customers):,}")
    print(f"- Products: {len(products):,}")
    print(f"- Sales Records: {len(sales):,}")
    
    # Customer analysis
    print(f"\nCustomer Analysis:")
    if 'Gender' in customers.columns:
        gender_dist = customers['Gender'].value_counts()
        print(f"Gender Distribution:\n{gender_dist}")
    
    if 'Country' in customers.columns:
        country_dist = customers['Country'].value_counts().head(5)
        print(f"\nTop 5 Countries:\n{country_dist}")
    
    # Sales analysis
    if 'Quantity' in sales.columns:
        total_quantity = sales['Quantity'].sum()
        avg_quantity = sales['Quantity'].mean()
        print(f"\nSales Metrics:")
        print(f"- Total Quantity Sold: {total_quantity:,}")
        print(f"- Average Order Quantity: {avg_quantity:.2f}")
    
    # Product analysis
    if 'Category' in products.columns:
        category_dist = products['Category'].value_counts()
        print(f"\nProduct Categories:\n{category_dist}")
    
    # Create basic visualizations
    plt.figure(figsize=(15, 10))
    
    # Gender distribution
    if 'Gender' in customers.columns:
        plt.subplot(2, 2, 1)
        customers['Gender'].value_counts().plot(kind='pie', autopct='%1.1f%%')
        plt.title('Customer Gender Distribution')
    
    # Country distribution
    if 'Country' in customers.columns:
        plt.subplot(2, 2, 2)
        customers['Country'].value_counts().head(5).plot(kind='bar')
        plt.title('Top 5 Countries')
        plt.xticks(rotation=45)
    
    # Product categories
    if 'Category' in products.columns:
        plt.subplot(2, 2, 3)
        products['Category'].value_counts().plot(kind='bar')
        plt.title('Product Categories')
        plt.xticks(rotation=45)
    
    # Sales quantity distribution
    if 'Quantity' in sales.columns:
        plt.subplot(2, 2, 4)
        sales['Quantity'].hist(bins=20)
        plt.title('Sales Quantity Distribution')
        plt.xlabel('Quantity')
    
    plt.tight_layout()
    plt.savefig('visualizations/basic_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"\nAnalysis complete! Visualization saved to visualizations/basic_analysis.png")
    
    # Business recommendations
    print(f"\nKey Recommendations:")
    print("1. Focus on top-performing customer segments")
    print("2. Optimize inventory for popular product categories")
    print("3. Expand marketing in high-potential countries")
    print("4. Analyze seasonal trends for better forecasting")

if __name__ == "__main__":
    analyze_data()