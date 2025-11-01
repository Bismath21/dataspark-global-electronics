"""
Data processing module for DataSpark project.
Handles data loading, cleaning, and preprocessing operations.
"""

import pandas as pd
import numpy as np
from datetime import datetime
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataProcessor:
    """Handle data loading and preprocessing operations."""
    
    def __init__(self, data_path: str = "data/raw"):
        """Initialize DataProcessor with data path."""
        self.data_path = Path(data_path)
        self.datasets = {}
        
    def load_datasets(self) -> dict:
        """Load all CSV datasets from the data path."""
        dataset_files = {
            'customers': 'customers.csv',
            'products': 'products.csv',
            'sales': 'sales.csv',
            'stores': 'stores.csv',
            'exchange_rates': 'exchange_rates.csv'
        }
        
        for name, filename in dataset_files.items():
            file_path = self.data_path / filename
            try:
                self.datasets[name] = pd.read_csv(file_path)
                logger.info(f"Loaded {name} dataset: {len(self.datasets[name])} records")
            except FileNotFoundError:
                logger.warning(f"File not found: {file_path}")
                self.datasets[name] = None
                
        return self.datasets
    
    def clean_customers_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess customers dataset."""
        if df is None:
            return None
            
        df_clean = df.copy()
        
        # Handle missing values
        df_clean.dropna(subset=['CustomerKey'], inplace=True)
        
        # Convert birthday and calculate age
        if 'Birthday' in df_clean.columns:
            df_clean['Birthday'] = pd.to_datetime(df_clean['Birthday'], errors='coerce')
            current_year = datetime.now().year
            df_clean['Age'] = current_year - df_clean['Birthday'].dt.year
            
        # Clean text columns
        text_columns = ['Name', 'City', 'State', 'Country', 'Continent']
        for col in text_columns:
            if col in df_clean.columns:
                df_clean[col] = df_clean[col].astype(str).str.strip().str.title()
                
        return df_clean
    
    def clean_products_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess products dataset."""
        if df is None:
            return None
            
        df_clean = df.copy()
        
        # Handle missing values
        df_clean.dropna(subset=['ProductKey'], inplace=True)
        
        # Convert price columns to numeric
        price_columns = ['Unit Cost USD', 'Unit Price USD']
        for col in price_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
                
        # Calculate profit margin
        if all(col in df_clean.columns for col in price_columns):
            cost_col = 'Unit Cost USD'
            price_col = 'Unit Price USD'
            df_clean['Profit_Margin'] = (
                (df_clean[price_col] - df_clean[cost_col]) / df_clean[price_col] * 100
            )
            
        return df_clean
    
    def clean_sales_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess sales dataset."""
        if df is None:
            return None
            
        df_clean = df.copy()
        
        # Handle missing values
        df_clean.dropna(subset=['Order Number'], inplace=True)
        
        # Convert date columns
        date_columns = ['Order Date', 'Delivery Date']
        for col in date_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce')
                
        # Convert numeric columns
        numeric_columns = ['Quantity', 'Unit Cost USD', 'Unit Price USD']
        for col in numeric_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
                
        return df_clean
    
    def process_all_datasets(self) -> dict:
        """Process all loaded datasets."""
        processed_data = {}
        
        if self.datasets.get('customers') is not None:
            processed_data['customers'] = self.clean_customers_data(self.datasets['customers'])
            
        if self.datasets.get('products') is not None:
            processed_data['products'] = self.clean_products_data(self.datasets['products'])
            
        if self.datasets.get('sales') is not None:
            processed_data['sales'] = self.clean_sales_data(self.datasets['sales'])
            
        # Store and exchange rates need minimal processing
        processed_data['stores'] = self.datasets.get('stores')
        processed_data['exchange_rates'] = self.datasets.get('exchange_rates')
        
        return processed_data
    
    def save_processed_data(self, processed_data: dict, output_path: str = "data/processed"):
        """Save processed datasets to CSV files."""
        output_dir = Path(output_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        for name, df in processed_data.items():
            if df is not None:
                file_path = output_dir / f"{name}_cleaned.csv"
                df.to_csv(file_path, index=False)
                logger.info(f"Saved {name} to {file_path}")