"""
Analysis module for DataSpark project.
Handles exploratory data analysis and visualization.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class DataAnalyzer:
    """Perform exploratory data analysis on Global Electronics data."""
    
    def __init__(self, data_path: str = "data/processed"):
        """Initialize analyzer with processed data path."""
        self.data_path = Path(data_path)
        self.datasets = {}
        self.results = {}
        
    def load_processed_data(self) -> dict:
        """Load processed datasets."""
        dataset_files = [
            'customers_cleaned.csv',
            'products_cleaned.csv', 
            'sales_cleaned.csv',
            'stores_cleaned.csv',
            'exchange_rates_cleaned.csv'
        ]
        
        for filename in dataset_files:
            name = filename.replace('_cleaned.csv', '')
            file_path = self.data_path / filename
            
            try:
                self.datasets[name] = pd.read_csv(file_path)
                logger.info(f"Loaded {name}: {len(self.datasets[name])} records")
            except FileNotFoundError:
                logger.warning(f"File not found: {file_path}")
                self.datasets[name] = None
                
        return self.datasets
    
    def analyze_customers(self) -> dict:
        """Analyze customer demographics and behavior."""
        df = self.datasets.get('customers')
        if df is None:
            return {}
            
        analysis = {
            'total_customers': len(df),
            'gender_distribution': df['Gender'].value_counts().to_dict() if 'Gender' in df.columns else {},
            'age_stats': df['Age'].describe().to_dict() if 'Age' in df.columns else {},
            'top_countries': df['Country'].value_counts().head(10).to_dict() if 'Country' in df.columns else {}
        }
        
        self.results['customer_analysis'] = analysis
        return analysis
    
    def analyze_sales(self) -> dict:
        """Analyze sales performance and trends."""
        df = self.datasets.get('sales')
        if df is None:
            return {}
            
        # Calculate total sales if price columns exist
        if 'Quantity' in df.columns and 'Unit Price USD' in df.columns:
            df['Total_Sales'] = df['Quantity'] * df['Unit Price USD']
            
        analysis = {
            'total_orders': df['Order Number'].nunique() if 'Order Number' in df.columns else 0,
            'total_revenue': df['Total_Sales'].sum() if 'Total_Sales' in df.columns else 0,
            'avg_order_value': df.groupby('Order Number')['Total_Sales'].sum().mean() if 'Total_Sales' in df.columns else 0,
            'total_quantity': df['Quantity'].sum() if 'Quantity' in df.columns else 0
        }
        
        self.results['sales_analysis'] = analysis
        return analysis
    
    def analyze_products(self) -> dict:
        """Analyze product performance and profitability."""
        df = self.datasets.get('products')
        if df is None:
            return {}
            
        analysis = {
            'total_products': len(df),
            'avg_profit_margin': df['Profit_Margin'].mean() if 'Profit_Margin' in df.columns else 0,
            'category_distribution': df['Category'].value_counts().to_dict() if 'Category' in df.columns else {},
            'price_stats': df['Unit Price USD'].describe().to_dict() if 'Unit Price USD' in df.columns else {}
        }
        
        self.results['product_analysis'] = analysis
        return analysis
    
    def create_visualizations(self, output_path: str = "visualizations") -> None:
        """Create and save visualizations."""
        output_dir = Path(output_path)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Set style
        plt.style.use('default')
        sns.set_palette("husl")
        
        # Customer analysis plots
        if self.datasets.get('customers') is not None:
            self._plot_customer_analysis(output_dir)
            
        # Sales analysis plots  
        if self.datasets.get('sales') is not None:
            self._plot_sales_analysis(output_dir)
            
        # Product analysis plots
        if self.datasets.get('products') is not None:
            self._plot_product_analysis(output_dir)
            
    def _plot_customer_analysis(self, output_dir: Path) -> None:
        """Create customer analysis visualizations."""
        df = self.datasets['customers']
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Customer Analysis Dashboard', fontsize=16)
        
        # Gender distribution
        if 'Gender' in df.columns:
            df['Gender'].value_counts().plot(kind='pie', ax=axes[0, 0], autopct='%1.1f%%')
            axes[0, 0].set_title('Gender Distribution')
            
        # Age distribution
        if 'Age' in df.columns:
            df['Age'].hist(bins=20, ax=axes[0, 1])
            axes[0, 1].set_title('Age Distribution')
            axes[0, 1].set_xlabel('Age')
            
        # Top countries
        if 'Country' in df.columns:
            df['Country'].value_counts().head(10).plot(kind='bar', ax=axes[1, 0])
            axes[1, 0].set_title('Top 10 Countries')
            axes[1, 0].tick_params(axis='x', rotation=45)
            
        # Continent distribution
        if 'Continent' in df.columns:
            df['Continent'].value_counts().plot(kind='bar', ax=axes[1, 1])
            axes[1, 1].set_title('Continent Distribution')
            
        plt.tight_layout()
        plt.savefig(output_dir / 'customer_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _plot_sales_analysis(self, output_dir: Path) -> None:
        """Create sales analysis visualizations."""
        df = self.datasets['sales']
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Sales Analysis Dashboard', fontsize=16)
        
        # Calculate total sales
        if 'Quantity' in df.columns and 'Unit Price USD' in df.columns:
            df['Total_Sales'] = df['Quantity'] * df['Unit Price USD']
            
        # Sales distribution
        if 'Total_Sales' in df.columns:
            df['Total_Sales'].hist(bins=50, ax=axes[0, 0])
            axes[0, 0].set_title('Sales Amount Distribution')
            
        # Quantity distribution
        if 'Quantity' in df.columns:
            df['Quantity'].hist(bins=30, ax=axes[0, 1])
            axes[0, 1].set_title('Quantity Distribution')
            
        plt.tight_layout()
        plt.savefig(output_dir / 'sales_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def _plot_product_analysis(self, output_dir: Path) -> None:
        """Create product analysis visualizations."""
        df = self.datasets['products']
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Product Analysis Dashboard', fontsize=16)
        
        # Category distribution
        if 'Category' in df.columns:
            df['Category'].value_counts().plot(kind='bar', ax=axes[0, 0])
            axes[0, 0].set_title('Product Categories')
            axes[0, 0].tick_params(axis='x', rotation=45)
            
        # Price distribution
        if 'Unit Price USD' in df.columns:
            df['Unit Price USD'].hist(bins=30, ax=axes[0, 1])
            axes[0, 1].set_title('Price Distribution')
            
        # Profit margin distribution
        if 'Profit_Margin' in df.columns:
            df['Profit_Margin'].hist(bins=30, ax=axes[1, 0])
            axes[1, 0].set_title('Profit Margin Distribution')
            
        plt.tight_layout()
        plt.savefig(output_dir / 'product_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
    def generate_report(self) -> dict:
        """Generate comprehensive analysis report."""
        report = {
            'summary': {
                'total_customers': self.results.get('customer_analysis', {}).get('total_customers', 0),
                'total_products': self.results.get('product_analysis', {}).get('total_products', 0),
                'total_revenue': self.results.get('sales_analysis', {}).get('total_revenue', 0),
                'total_orders': self.results.get('sales_analysis', {}).get('total_orders', 0)
            },
            'insights': self.results,
            'recommendations': [
                "Focus marketing on top-performing customer segments",
                "Optimize inventory for high-margin products", 
                "Expand in regions with strong sales performance",
                "Implement targeted promotions for underperforming products"
            ]
        }
        
        return report