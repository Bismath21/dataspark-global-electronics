"""
DataSpark: Global Electronics Analysis Pipeline
Main execution script for the complete analysis workflow
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_cleaning.data_preprocessing import DataPreprocessor
from eda.exploratory_analysis import EDAAnalyzer
from database.database_setup import DatabaseManager

def run_complete_pipeline():
    """Execute the complete DataSpark analysis pipeline"""
    
    print("=" * 60)
    print("DATASPARK: GLOBAL ELECTRONICS ANALYSIS PIPELINE")
    print("=" * 60)
    
    # Step 1: Data Preprocessing
    print("\n🔄 STEP 1: DATA PREPROCESSING")
    print("-" * 40)
    
    preprocessor = DataPreprocessor()
    
    # Load raw data
    print("Loading raw datasets...")
    preprocessor.load_data("data/raw")
    
    # Clean all datasets
    print("Cleaning and preprocessing data...")
    preprocessor.clean_all_data()
    
    # Save cleaned data
    print("Saving cleaned datasets...")
    preprocessor.save_cleaned_data("data/processed")
    
    # Step 2: Database Setup
    print("\n🗄️ STEP 2: DATABASE SETUP")
    print("-" * 40)
    
    db_manager = DatabaseManager(db_type='sqlite', database='global_electronics')
    
    if db_manager.create_connection():
        print("Creating database tables...")
        db_manager.create_tables()
        
        print("Loading data into database...")
        db_manager.load_data_to_db("data/processed")
        
        # Test database
        test_result = db_manager.execute_query("SELECT COUNT(*) as total_customers FROM customers;")
        if test_result is not None:
            print(f"✅ Database setup complete! Total customers: {test_result.iloc[0]['total_customers']}")
        
        db_manager.close_connection()
    
    # Step 3: Exploratory Data Analysis
    print("\n📊 STEP 3: EXPLORATORY DATA ANALYSIS")
    print("-" * 40)
    
    analyzer = EDAAnalyzer()
    analyzer.load_cleaned_data("data/processed")
    
    print("Performing customer analysis...")
    analyzer.customer_analysis()
    
    print("Performing sales analysis...")
    analyzer.sales_analysis()
    
    print("Performing product analysis...")
    analyzer.product_analysis()
    
    print("Performing store analysis...")
    analyzer.store_analysis()
    
    print("Generating summary report...")
    analyzer.generate_summary_report()
    
    # Step 4: Business Intelligence Queries
    print("\n💼 STEP 4: BUSINESS INTELLIGENCE")
    print("-" * 40)
    
    print("Business insight queries are available in sql_queries/business_insights_queries.sql")
    print("Connect your SQL database to Power BI or Tableau for interactive dashboards")
    
    print("\n" + "=" * 60)
    print("✅ DATASPARK ANALYSIS PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    print("\n📋 NEXT STEPS:")
    print("1. Review generated visualizations in the visualizations/ folder")
    print("2. Execute SQL queries for business insights")
    print("3. Connect database to Power BI/Tableau for dashboards")
    print("4. Review analysis findings and recommendations")

if __name__ == "__main__":
    try:
        run_complete_pipeline()
    except Exception as e:
        print(f"❌ Pipeline execution failed: {e}")
        print("Please check your data files and dependencies.")