import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class DataPreprocessor:
    def __init__(self):
        self.customers_df = None
        self.products_df = None
        self.sales_df = None
        self.stores_df = None
        self.exchange_rates_df = None
    
    def load_data(self, data_path):
        """Load all datasets from the specified path"""
        try:
            self.customers_df = pd.read_csv(f"{data_path}/customers.csv")
            self.products_df = pd.read_csv(f"{data_path}/products.csv")
            self.sales_df = pd.read_csv(f"{data_path}/sales.csv")
            self.stores_df = pd.read_csv(f"{data_path}/stores.csv")
            self.exchange_rates_df = pd.read_csv(f"{data_path}/exchange_rates.csv")
            print("All datasets loaded successfully!")
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def clean_customers_data(self):
        """Clean and preprocess customers data"""
        if self.customers_df is not None:
            # Handle missing values
            self.customers_df.dropna(subset=['CustomerKey'], inplace=True)
            
            # Convert birthday to datetime and calculate age
            self.customers_df['Birthday'] = pd.to_datetime(self.customers_df['Birthday'], errors='coerce')
            current_year = datetime.now().year
            self.customers_df['Age'] = current_year - self.customers_df['Birthday'].dt.year
            
            # Clean text columns
            text_columns = ['Name', 'City', 'State', 'Country', 'Continent']
            for col in text_columns:
                if col in self.customers_df.columns:
                    self.customers_df[col] = self.customers_df[col].str.strip().str.title()
            
            print("Customers data cleaned successfully!")
    
    def clean_products_data(self):
        """Clean and preprocess products data"""
        if self.products_df is not None:
            # Handle missing values
            self.products_df.dropna(subset=['ProductKey'], inplace=True)
            
            # Convert price columns to numeric
            price_columns = ['Unit Cost USD', 'Unit Price USD']
            for col in price_columns:
                if col in self.products_df.columns:
                    self.products_df[col] = pd.to_numeric(self.products_df[col], errors='coerce')
            
            # Calculate profit margin
            if 'Unit Cost USD' in self.products_df.columns and 'Unit Price USD' in self.products_df.columns:
                self.products_df['Profit_Margin'] = ((self.products_df['Unit Price USD'] - self.products_df['Unit Cost USD']) / self.products_df['Unit Price USD'] * 100)
            
            print("Products data cleaned successfully!")
    
    def clean_sales_data(self):
        """Clean and preprocess sales data"""
        if self.sales_df is not None:
            # Handle missing values
            self.sales_df.dropna(subset=['Order Number'], inplace=True)
            
            # Convert date columns
            date_columns = ['Order Date', 'Delivery Date']
            for col in date_columns:
                if col in self.sales_df.columns:
                    self.sales_df[col] = pd.to_datetime(self.sales_df[col], errors='coerce')
            
            # Convert numeric columns
            numeric_columns = ['Quantity', 'Unit Cost USD', 'Unit Price USD']
            for col in numeric_columns:
                if col in self.sales_df.columns:
                    self.sales_df[col] = pd.to_numeric(self.sales_df[col], errors='coerce')
            
            print("Sales data cleaned successfully!")
    
    def clean_stores_data(self):
        """Clean and preprocess stores data"""
        if self.stores_df is not None:
            # Handle missing values
            self.stores_df.dropna(subset=['StoreKey'], inplace=True)
            
            # Convert date columns
            if 'Open Date' in self.stores_df.columns:
                self.stores_df['Open Date'] = pd.to_datetime(self.stores_df['Open Date'], errors='coerce')
            
            # Convert numeric columns
            if 'Square Meters' in self.stores_df.columns:
                self.stores_df['Square Meters'] = pd.to_numeric(self.stores_df['Square Meters'], errors='coerce')
            
            print("Stores data cleaned successfully!")
    
    def clean_exchange_rates_data(self):
        """Clean and preprocess exchange rates data"""
        if self.exchange_rates_df is not None:
            # Convert date column
            if 'Date' in self.exchange_rates_df.columns:
                self.exchange_rates_df['Date'] = pd.to_datetime(self.exchange_rates_df['Date'], errors='coerce')
            
            # Convert exchange rate to numeric
            if 'Exchange' in self.exchange_rates_df.columns:
                self.exchange_rates_df['Exchange'] = pd.to_numeric(self.exchange_rates_df['Exchange'], errors='coerce')
            
            print("Exchange rates data cleaned successfully!")
    
    def clean_all_data(self):
        """Clean all datasets"""
        self.clean_customers_data()
        self.clean_products_data()
        self.clean_sales_data()
        self.clean_stores_data()
        self.clean_exchange_rates_data()
    
    def save_cleaned_data(self, output_path):
        """Save cleaned datasets"""
        try:
            self.customers_df.to_csv(f"{output_path}/customers_cleaned.csv", index=False)
            self.products_df.to_csv(f"{output_path}/products_cleaned.csv", index=False)
            self.sales_df.to_csv(f"{output_path}/sales_cleaned.csv", index=False)
            self.stores_df.to_csv(f"{output_path}/stores_cleaned.csv", index=False)
            self.exchange_rates_df.to_csv(f"{output_path}/exchange_rates_cleaned.csv", index=False)
            print("All cleaned datasets saved successfully!")
        except Exception as e:
            print(f"Error saving data: {e}")

if __name__ == "__main__":
    # Initialize preprocessor
    preprocessor = DataPreprocessor()
    
    # Load data (update path as needed)
    preprocessor.load_data("../data/raw")
    
    # Clean all data
    preprocessor.clean_all_data()
    
    # Save cleaned data
    preprocessor.save_cleaned_data("../data/processed")