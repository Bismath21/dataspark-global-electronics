import pandas as pd
import sqlalchemy as sa
from sqlalchemy import create_engine, text
import pymysql
import os

class DatabaseManager:
    def __init__(self, db_type='mysql', host='localhost', port=3306, username='root', password='', database='global_electronics'):
        self.db_type = db_type
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.database = database
        self.engine = None
        
    def create_connection(self):
        """Create database connection"""
        try:
            if self.db_type == 'mysql':
                connection_string = f"mysql+pymysql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
            elif self.db_type == 'postgresql':
                connection_string = f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
            else:
                connection_string = f"sqlite:///{self.database}.db"
            
            self.engine = create_engine(connection_string)
            print(f"Connected to {self.db_type} database successfully!")
            return True
        except Exception as e:
            print(f"Error connecting to database: {e}")
            return False
    
    def create_tables(self):
        """Create tables for all datasets"""
        try:
            # Customers table
            customers_ddl = """
            CREATE TABLE IF NOT EXISTS customers (
                CustomerKey INT PRIMARY KEY,
                Gender VARCHAR(10),
                Name VARCHAR(100),
                City VARCHAR(50),
                State_Code VARCHAR(10),
                State VARCHAR(50),
                Zip_Code VARCHAR(20),
                Country VARCHAR(50),
                Continent VARCHAR(30),
                Birthday DATE,
                Age INT
            );
            """
            
            # Products table
            products_ddl = """
            CREATE TABLE IF NOT EXISTS products (
                ProductKey INT PRIMARY KEY,
                Product_Name VARCHAR(200),
                Brand VARCHAR(100),
                Color VARCHAR(50),
                Unit_Cost_USD DECIMAL(10,2),
                Unit_Price_USD DECIMAL(10,2),
                SubcategoryKey INT,
                Subcategory VARCHAR(100),
                CategoryKey INT,
                Category VARCHAR(100),
                Profit_Margin DECIMAL(5,2)
            );
            """
            
            # Sales table
            sales_ddl = """
            CREATE TABLE IF NOT EXISTS sales (
                Order_Number VARCHAR(50),
                Line_Item INT,
                Order_Date DATE,
                Delivery_Date DATE,
                CustomerKey INT,
                StoreKey INT,
                ProductKey INT,
                Quantity INT,
                Currency_Code VARCHAR(10),
                Unit_Cost_USD DECIMAL(10,2),
                Unit_Price_USD DECIMAL(10,2),
                FOREIGN KEY (CustomerKey) REFERENCES customers(CustomerKey),
                FOREIGN KEY (ProductKey) REFERENCES products(ProductKey),
                FOREIGN KEY (StoreKey) REFERENCES stores(StoreKey)
            );
            """
            
            # Stores table
            stores_ddl = """
            CREATE TABLE IF NOT EXISTS stores (
                StoreKey INT PRIMARY KEY,
                Country VARCHAR(50),
                State VARCHAR(50),
                Square_Meters INT,
                Open_Date DATE
            );
            """
            
            # Exchange rates table
            exchange_rates_ddl = """
            CREATE TABLE IF NOT EXISTS exchange_rates (
                Date DATE,
                Currency VARCHAR(10),
                Exchange_Rate DECIMAL(10,6),
                PRIMARY KEY (Date, Currency)
            );
            """
            
            # Execute DDL statements
            with self.engine.connect() as conn:
                conn.execute(text(customers_ddl))
                conn.execute(text(products_ddl))
                conn.execute(text(stores_ddl))
                conn.execute(text(sales_ddl))
                conn.execute(text(exchange_rates_ddl))
                conn.commit()
            
            print("All tables created successfully!")
            
        except Exception as e:
            print(f"Error creating tables: {e}")
    
    def load_data_to_db(self, data_path):
        """Load cleaned data into database tables"""
        try:
            # Load customers data
            customers_df = pd.read_csv(f"{data_path}/customers_cleaned.csv")
            customers_df.to_sql('customers', self.engine, if_exists='replace', index=False)
            print("Customers data loaded successfully!")
            
            # Load products data
            products_df = pd.read_csv(f"{data_path}/products_cleaned.csv")
            products_df.to_sql('products', self.engine, if_exists='replace', index=False)
            print("Products data loaded successfully!")
            
            # Load stores data
            stores_df = pd.read_csv(f"{data_path}/stores_cleaned.csv")
            stores_df.to_sql('stores', self.engine, if_exists='replace', index=False)
            print("Stores data loaded successfully!")
            
            # Load sales data
            sales_df = pd.read_csv(f"{data_path}/sales_cleaned.csv")
            sales_df.to_sql('sales', self.engine, if_exists='replace', index=False)
            print("Sales data loaded successfully!")
            
            # Load exchange rates data
            exchange_rates_df = pd.read_csv(f"{data_path}/exchange_rates_cleaned.csv")
            exchange_rates_df.to_sql('exchange_rates', self.engine, if_exists='replace', index=False)
            print("Exchange rates data loaded successfully!")
            
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def execute_query(self, query):
        """Execute SQL query and return results"""
        try:
            result = pd.read_sql(query, self.engine)
            return result
        except Exception as e:
            print(f"Error executing query: {e}")
            return None
    
    def close_connection(self):
        """Close database connection"""
        if self.engine:
            self.engine.dispose()
            print("Database connection closed!")

if __name__ == "__main__":
    # Initialize database manager (update credentials as needed)
    db_manager = DatabaseManager(
        db_type='sqlite',  # Change to 'mysql' or 'postgresql' as needed
        database='global_electronics'
    )
    
    # Create connection
    if db_manager.create_connection():
        # Create tables
        db_manager.create_tables()
        
        # Load data (update path as needed)
        db_manager.load_data_to_db("../data/processed")
        
        # Test query
        test_query = "SELECT COUNT(*) as customer_count FROM customers;"
        result = db_manager.execute_query(test_query)
        if result is not None:
            print(f"Test query result: {result}")
        
        # Close connection
        db_manager.close_connection()