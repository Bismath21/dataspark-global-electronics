"""
Database management module for DataSpark project.
Handles database connections and data loading operations.
"""

import pandas as pd
import sqlite3
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manage database operations for Global Electronics data."""
    
    def __init__(self, db_path: str = "data/global_electronics.db"):
        """Initialize database manager."""
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        
    def create_connection(self) -> sqlite3.Connection:
        """Create database connection."""
        try:
            conn = sqlite3.connect(self.db_path)
            logger.info(f"Connected to database: {self.db_path}")
            return conn
        except Exception as e:
            logger.error(f"Database connection failed: {e}")
            raise
            
    def create_tables(self) -> None:
        """Create database tables."""
        conn = self.create_connection()
        
        table_schemas = {
            'customers': '''
                CREATE TABLE IF NOT EXISTS customers (
                    CustomerKey INTEGER PRIMARY KEY,
                    Gender TEXT,
                    Name TEXT,
                    City TEXT,
                    State TEXT,
                    Country TEXT,
                    Continent TEXT,
                    Birthday DATE,
                    Age INTEGER
                )
            ''',
            'products': '''
                CREATE TABLE IF NOT EXISTS products (
                    ProductKey INTEGER PRIMARY KEY,
                    Product_Name TEXT,
                    Brand TEXT,
                    Color TEXT,
                    Unit_Cost_USD REAL,
                    Unit_Price_USD REAL,
                    Category TEXT,
                    Subcategory TEXT,
                    Profit_Margin REAL
                )
            ''',
            'sales': '''
                CREATE TABLE IF NOT EXISTS sales (
                    Order_Number TEXT,
                    Line_Item INTEGER,
                    Order_Date DATE,
                    Delivery_Date DATE,
                    CustomerKey INTEGER,
                    StoreKey INTEGER,
                    ProductKey INTEGER,
                    Quantity INTEGER,
                    Currency_Code TEXT,
                    Unit_Cost_USD REAL,
                    Unit_Price_USD REAL,
                    FOREIGN KEY (CustomerKey) REFERENCES customers(CustomerKey),
                    FOREIGN KEY (ProductKey) REFERENCES products(ProductKey)
                )
            ''',
            'stores': '''
                CREATE TABLE IF NOT EXISTS stores (
                    StoreKey INTEGER PRIMARY KEY,
                    Country TEXT,
                    State TEXT,
                    Square_Meters INTEGER,
                    Open_Date DATE
                )
            ''',
            'exchange_rates': '''
                CREATE TABLE IF NOT EXISTS exchange_rates (
                    Date DATE,
                    Currency TEXT,
                    Exchange_Rate REAL,
                    PRIMARY KEY (Date, Currency)
                )
            '''
        }
        
        try:
            cursor = conn.cursor()
            for table_name, schema in table_schemas.items():
                cursor.execute(schema)
                logger.info(f"Created table: {table_name}")
            conn.commit()
        except Exception as e:
            logger.error(f"Table creation failed: {e}")
            raise
        finally:
            conn.close()
            
    def load_data_to_database(self, data_path: str = "data/processed") -> None:
        """Load processed data into database."""
        data_dir = Path(data_path)
        conn = self.create_connection()
        
        dataset_files = {
            'customers': 'customers_cleaned.csv',
            'products': 'products_cleaned.csv',
            'sales': 'sales_cleaned.csv',
            'stores': 'stores_cleaned.csv',
            'exchange_rates': 'exchange_rates_cleaned.csv'
        }
        
        try:
            for table_name, filename in dataset_files.items():
                file_path = data_dir / filename
                
                if file_path.exists():
                    df = pd.read_csv(file_path)
                    df.to_sql(table_name, conn, if_exists='replace', index=False)
                    logger.info(f"Loaded {len(df)} records into {table_name}")
                else:
                    logger.warning(f"File not found: {file_path}")
                    
        except Exception as e:
            logger.error(f"Data loading failed: {e}")
            raise
        finally:
            conn.close()
            
    def execute_query(self, query: str) -> pd.DataFrame:
        """Execute SQL query and return results."""
        conn = self.create_connection()
        
        try:
            result = pd.read_sql_query(query, conn)
            return result
        except Exception as e:
            logger.error(f"Query execution failed: {e}")
            raise
        finally:
            conn.close()
            
    def get_business_insights(self) -> dict:
        """Execute key business insight queries."""
        insights = {}
        
        queries = {
            'top_customers': '''
                SELECT c.Name, c.Country, SUM(s.Quantity * s.Unit_Price_USD) as Total_Purchase
                FROM customers c
                JOIN sales s ON c.CustomerKey = s.CustomerKey
                GROUP BY c.CustomerKey, c.Name, c.Country
                ORDER BY Total_Purchase DESC
                LIMIT 10
            ''',
            'monthly_sales': '''
                SELECT strftime('%Y-%m', Order_Date) as Month,
                       SUM(Quantity * Unit_Price_USD) as Monthly_Revenue,
                       COUNT(DISTINCT Order_Number) as Monthly_Orders
                FROM sales
                GROUP BY strftime('%Y-%m', Order_Date)
                ORDER BY Month
            ''',
            'product_performance': '''
                SELECT p.Product_Name, p.Category,
                       SUM(s.Quantity) as Total_Quantity_Sold,
                       SUM(s.Quantity * s.Unit_Price_USD) as Total_Revenue
                FROM products p
                JOIN sales s ON p.ProductKey = s.ProductKey
                GROUP BY p.ProductKey, p.Product_Name, p.Category
                ORDER BY Total_Revenue DESC
                LIMIT 10
            '''
        }
        
        for insight_name, query in queries.items():
            try:
                insights[insight_name] = self.execute_query(query)
                logger.info(f"Generated insight: {insight_name}")
            except Exception as e:
                logger.warning(f"Failed to generate {insight_name}: {e}")
                insights[insight_name] = pd.DataFrame()
                
        return insights