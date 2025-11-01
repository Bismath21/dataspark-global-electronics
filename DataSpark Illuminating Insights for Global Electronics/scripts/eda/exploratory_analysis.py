import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

class EDAAnalyzer:
    def __init__(self):
        self.customers_df = None
        self.products_df = None
        self.sales_df = None
        self.stores_df = None
        self.exchange_rates_df = None
        
    def load_cleaned_data(self, data_path):
        """Load cleaned datasets"""
        try:
            self.customers_df = pd.read_csv(f"{data_path}/customers_cleaned.csv")
            self.products_df = pd.read_csv(f"{data_path}/products_cleaned.csv")
            self.sales_df = pd.read_csv(f"{data_path}/sales_cleaned.csv")
            self.stores_df = pd.read_csv(f"{data_path}/stores_cleaned.csv")
            self.exchange_rates_df = pd.read_csv(f"{data_path}/exchange_rates_cleaned.csv")
            print("All cleaned datasets loaded successfully!")
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def customer_analysis(self):
        """Perform customer demographic and behavioral analysis"""
        print("=== CUSTOMER ANALYSIS ===")
        
        # Gender distribution
        gender_dist = self.customers_df['Gender'].value_counts()
        print(f"Gender Distribution:\n{gender_dist}\n")
        
        # Age distribution
        age_stats = self.customers_df['Age'].describe()
        print(f"Age Statistics:\n{age_stats}\n")
        
        # Geographic distribution
        country_dist = self.customers_df['Country'].value_counts().head(10)
        print(f"Top 10 Countries by Customer Count:\n{country_dist}\n")
        
        # Visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Gender distribution
        self.customers_df['Gender'].value_counts().plot(kind='pie', ax=axes[0,0], autopct='%1.1f%%')
        axes[0,0].set_title('Gender Distribution')
        
        # Age distribution
        self.customers_df['Age'].hist(bins=20, ax=axes[0,1])
        axes[0,1].set_title('Age Distribution')
        axes[0,1].set_xlabel('Age')
        
        # Country distribution
        country_dist.plot(kind='bar', ax=axes[1,0])
        axes[1,0].set_title('Top 10 Countries')
        axes[1,0].tick_params(axis='x', rotation=45)
        
        # Continent distribution
        self.customers_df['Continent'].value_counts().plot(kind='bar', ax=axes[1,1])
        axes[1,1].set_title('Continent Distribution')
        
        plt.tight_layout()
        plt.savefig('../../visualizations/customer_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def sales_analysis(self):
        """Perform sales performance analysis"""
        print("=== SALES ANALYSIS ===")
        
        # Convert date columns
        self.sales_df['Order Date'] = pd.to_datetime(self.sales_df['Order Date'])
        
        # Calculate total sales
        self.sales_df['Total_Sales'] = self.sales_df['Quantity'] * self.sales_df['Unit Price USD']
        
        # Overall sales metrics
        total_revenue = self.sales_df['Total_Sales'].sum()
        total_orders = self.sales_df['Order Number'].nunique()
        avg_order_value = self.sales_df.groupby('Order Number')['Total_Sales'].sum().mean()
        
        print(f"Total Revenue: ${total_revenue:,.2f}")
        print(f"Total Orders: {total_orders:,}")
        print(f"Average Order Value: ${avg_order_value:.2f}\n")
        
        # Sales by month
        self.sales_df['Year_Month'] = self.sales_df['Order Date'].dt.to_period('M')
        monthly_sales = self.sales_df.groupby('Year_Month')['Total_Sales'].sum()
        
        # Top products by revenue
        product_sales = self.sales_df.groupby('ProductKey')['Total_Sales'].sum().sort_values(ascending=False).head(10)
        
        # Visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Monthly sales trend
        monthly_sales.plot(ax=axes[0,0])
        axes[0,0].set_title('Monthly Sales Trend')
        axes[0,0].tick_params(axis='x', rotation=45)
        
        # Top products
        product_sales.plot(kind='bar', ax=axes[0,1])
        axes[0,1].set_title('Top 10 Products by Revenue')
        axes[0,1].tick_params(axis='x', rotation=45)
        
        # Sales distribution
        self.sales_df['Total_Sales'].hist(bins=50, ax=axes[1,0])
        axes[1,0].set_title('Sales Amount Distribution')
        axes[1,0].set_xlabel('Sales Amount')
        
        # Quantity distribution
        self.sales_df['Quantity'].hist(bins=30, ax=axes[1,1])
        axes[1,1].set_title('Quantity Distribution')
        
        plt.tight_layout()
        plt.savefig('../../visualizations/sales_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def product_analysis(self):
        """Perform product performance analysis"""
        print("=== PRODUCT ANALYSIS ===")
        
        # Product profitability
        profit_stats = self.products_df['Profit_Margin'].describe()
        print(f"Profit Margin Statistics:\n{profit_stats}\n")
        
        # Category analysis
        if 'Category' in self.products_df.columns:
            category_dist = self.products_df['Category'].value_counts()
            print(f"Product Categories:\n{category_dist}\n")
        
        # Price analysis
        price_stats = self.products_df['Unit Price USD'].describe()
        print(f"Price Statistics:\n{price_stats}\n")
        
        # Visualizations
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Profit margin distribution
        self.products_df['Profit_Margin'].hist(bins=30, ax=axes[0,0])
        axes[0,0].set_title('Profit Margin Distribution')
        
        # Price distribution
        self.products_df['Unit Price USD'].hist(bins=30, ax=axes[0,1])
        axes[0,1].set_title('Price Distribution')
        
        # Category distribution (if available)
        if 'Category' in self.products_df.columns:
            self.products_df['Category'].value_counts().plot(kind='bar', ax=axes[1,0])
            axes[1,0].set_title('Product Categories')
            axes[1,0].tick_params(axis='x', rotation=45)
        
        # Price vs Profit Margin scatter
        axes[1,1].scatter(self.products_df['Unit Price USD'], self.products_df['Profit_Margin'])
        axes[1,1].set_xlabel('Unit Price USD')
        axes[1,1].set_ylabel('Profit Margin %')
        axes[1,1].set_title('Price vs Profit Margin')
        
        plt.tight_layout()
        plt.savefig('../../visualizations/product_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def store_analysis(self):
        """Perform store performance analysis"""
        print("=== STORE ANALYSIS ===")
        
        # Store size statistics
        if 'Square Meters' in self.stores_df.columns:
            size_stats = self.stores_df['Square Meters'].describe()
            print(f"Store Size Statistics:\n{size_stats}\n")
        
        # Store count by country
        if 'Country' in self.stores_df.columns:
            store_by_country = self.stores_df['Country'].value_counts()
            print(f"Stores by Country:\n{store_by_country}\n")
        
        # Visualizations
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        # Store size distribution
        if 'Square Meters' in self.stores_df.columns:
            self.stores_df['Square Meters'].hist(bins=20, ax=axes[0])
            axes[0].set_title('Store Size Distribution')
            axes[0].set_xlabel('Square Meters')
        
        # Stores by country
        if 'Country' in self.stores_df.columns:
            store_by_country.head(10).plot(kind='bar', ax=axes[1])
            axes[1].set_title('Top 10 Countries by Store Count')
            axes[1].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.savefig('../../visualizations/store_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def generate_summary_report(self):
        """Generate summary insights"""
        print("=== SUMMARY INSIGHTS ===")
        
        # Key metrics
        total_customers = len(self.customers_df)
        total_products = len(self.products_df)
        total_stores = len(self.stores_df)
        
        print(f"Total Customers: {total_customers:,}")
        print(f"Total Products: {total_products:,}")
        print(f"Total Stores: {total_stores:,}")
        
        if hasattr(self.sales_df, 'Total_Sales'):
            total_revenue = self.sales_df['Total_Sales'].sum()
            print(f"Total Revenue: ${total_revenue:,.2f}")
        
        print("\n=== RECOMMENDATIONS ===")
        print("1. Focus marketing efforts on top-performing customer segments")
        print("2. Optimize inventory for high-margin products")
        print("3. Expand in regions with strong sales performance")
        print("4. Implement targeted promotions for underperforming products")
        print("5. Consider store expansion in high-potential markets")

if __name__ == "__main__":
    # Initialize analyzer
    analyzer = EDAAnalyzer()
    
    # Load cleaned data
    analyzer.load_cleaned_data("../data/processed")
    
    # Perform all analyses
    analyzer.customer_analysis()
    analyzer.sales_analysis()
    analyzer.product_analysis()
    analyzer.store_analysis()
    analyzer.generate_summary_report()