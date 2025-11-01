"""
DataSpark: Global Electronics Analysis Pipeline
Main execution script following modular architecture and PEP-8 standards.
"""

import sys
import logging
from pathlib import Path

# Add src to path for imports
sys.path.append(str(Path(__file__).parent / "src"))

from data_processor import DataProcessor
from analyzer import DataAnalyzer
from database_manager import DatabaseManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_sample_data():
    """Create sample datasets for demonstration purposes."""
    import pandas as pd
    import numpy as np
    from datetime import datetime, timedelta
    
    # Create data directory
    data_dir = Path("data/raw")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Sample customers
    customers = pd.DataFrame({
        'CustomerKey': range(1, 101),
        'Gender': np.random.choice(['Male', 'Female'], 100),
        'Name': [f'Customer_{i}' for i in range(1, 101)],
        'City': np.random.choice(['New York', 'London', 'Paris', 'Tokyo', 'Sydney'], 100),
        'State': np.random.choice(['NY', 'CA', 'TX', 'FL', 'WA'], 100),
        'Country': np.random.choice(['USA', 'UK', 'France', 'Japan', 'Australia'], 100),
        'Continent': np.random.choice(['North America', 'Europe', 'Asia', 'Oceania'], 100),
        'Birthday': pd.date_range('1960-01-01', '2000-12-31', periods=100)
    })
    
    # Sample products
    products = pd.DataFrame({
        'ProductKey': range(1, 51),
        'Product_Name': [f'Product_{i}' for i in range(1, 51)],
        'Brand': np.random.choice(['Samsung', 'Apple', 'Sony', 'LG', 'HP'], 50),
        'Color': np.random.choice(['Black', 'White', 'Silver', 'Blue', 'Red'], 50),
        'Unit Cost USD': np.random.uniform(50, 500, 50),
        'Unit Price USD': np.random.uniform(100, 800, 50),
        'Category': np.random.choice(['Electronics', 'Computers', 'Audio', 'Gaming'], 50),
        'Subcategory': np.random.choice(['Phones', 'Laptops', 'Headphones', 'Consoles'], 50)
    })
    
    # Sample sales
    sales = pd.DataFrame({
        'Order Number': [f'ORD_{i}' for i in range(1, 301)],
        'Line Item': range(1, 301),
        'Order Date': pd.date_range('2023-01-01', periods=300, freq='D')[:300],
        'Delivery Date': pd.date_range('2023-01-05', periods=300, freq='D')[:300],
        'CustomerKey': np.random.choice(range(1, 101), 300),
        'StoreKey': np.random.choice(range(1, 21), 300),
        'ProductKey': np.random.choice(range(1, 51), 300),
        'Quantity': np.random.randint(1, 5, 300),
        'Currency Code': np.random.choice(['USD', 'EUR', 'GBP', 'JPY'], 300),
        'Unit Cost USD': np.random.uniform(50, 500, 300),
        'Unit Price USD': np.random.uniform(100, 800, 300)
    })
    
    # Sample stores
    stores = pd.DataFrame({
        'StoreKey': range(1, 21),
        'Country': np.random.choice(['USA', 'UK', 'France', 'Japan', 'Australia'], 20),
        'State': np.random.choice(['NY', 'CA', 'TX', 'FL', 'WA'], 20),
        'Square Meters': np.random.randint(100, 1000, 20),
        'Open Date': pd.date_range('2010-01-01', '2020-12-31', periods=20)
    })
    
    # Sample exchange rates
    exchange_rates = pd.DataFrame({
        'Date': pd.date_range('2023-01-01', '2023-12-31', freq='D'),
        'Currency': 'EUR',
        'Exchange Rate': np.random.uniform(0.8, 0.9, 365)
    })
    
    # Save sample data
    customers.to_csv(data_dir / 'customers.csv', index=False)
    products.to_csv(data_dir / 'products.csv', index=False)
    sales.to_csv(data_dir / 'sales.csv', index=False)
    stores.to_csv(data_dir / 'stores.csv', index=False)
    exchange_rates.to_csv(data_dir / 'exchange_rates.csv', index=False)
    
    logger.info("Sample data created successfully")


def run_data_processing():
    """Execute data processing pipeline."""
    logger.info("Starting data processing pipeline")
    
    processor = DataProcessor()
    
    # Load datasets
    datasets = processor.load_datasets()
    
    # If no real data found, create sample data
    if all(df is None for df in datasets.values()):
        logger.info("No data files found. Creating sample data...")
        create_sample_data()
        datasets = processor.load_datasets()
    
    # Process datasets
    processed_data = processor.process_all_datasets()
    
    # Save processed data
    processor.save_processed_data(processed_data)
    
    logger.info("Data processing completed")
    return processed_data


def run_analysis():
    """Execute data analysis pipeline."""
    logger.info("Starting data analysis pipeline")
    
    analyzer = DataAnalyzer()
    
    # Load processed data
    datasets = analyzer.load_processed_data()
    
    # Perform analyses
    customer_analysis = analyzer.analyze_customers()
    sales_analysis = analyzer.analyze_sales()
    product_analysis = analyzer.analyze_products()
    
    # Create visualizations
    analyzer.create_visualizations()
    
    # Generate report
    report = analyzer.generate_report()
    
    logger.info("Data analysis completed")
    return report


def run_database_operations():
    """Execute database operations."""
    logger.info("Starting database operations")
    
    db_manager = DatabaseManager()
    
    # Create tables
    db_manager.create_tables()
    
    # Load data
    db_manager.load_data_to_database()
    
    # Generate business insights
    insights = db_manager.get_business_insights()
    
    logger.info("Database operations completed")
    return insights


def main():
    """Main execution function."""
    logger.info("=" * 60)
    logger.info("DATASPARK: GLOBAL ELECTRONICS ANALYSIS PIPELINE")
    logger.info("=" * 60)
    
    try:
        # Step 1: Data Processing
        logger.info("Step 1: Data Processing")
        processed_data = run_data_processing()
        
        # Step 2: Data Analysis
        logger.info("Step 2: Data Analysis")
        analysis_report = run_analysis()
        
        # Step 3: Database Operations
        logger.info("Step 3: Database Operations")
        business_insights = run_database_operations()
        
        # Display results
        logger.info("=" * 60)
        logger.info("ANALYSIS RESULTS")
        logger.info("=" * 60)
        
        print("\nSUMMARY METRICS:")
        summary = analysis_report.get('summary', {})
        for key, value in summary.items():
            print(f"- {key.replace('_', ' ').title()}: {value:,}")
        
        print("\nRECOMMENDations:")
        for i, rec in enumerate(analysis_report.get('recommendations', []), 1):
            print(f"{i}. {rec}")
        
        logger.info("Pipeline execution completed successfully!")
        
    except Exception as e:
        logger.error(f"Pipeline execution failed: {e}")
        raise


if __name__ == "__main__":
    main()