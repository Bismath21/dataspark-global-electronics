# DataSpark: Illuminating Insights for Global Electronics

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Code Style](https://img.shields.io/badge/Code%20Style-PEP8-orange.svg)](https://www.python.org/dev/peps/pep-0008/)

## Project Overview
Comprehensive Exploratory Data Analysis (EDA) for Global Electronics, a leading retailer of consumer electronics. This project uncovers valuable insights from customer, product, sales, store, and currency exchange data to enhance business operations and drive growth.

## Project Structure
```
DataSpark Illuminating Insights for Global Electronics/
├── src/                        # Source code modules
│   ├── __init__.py
│   ├── data_processor.py       # Data cleaning and preprocessing
│   ├── analyzer.py             # Exploratory data analysis
│   └── database_manager.py     # Database operations
├── data/
│   ├── raw/                    # Original datasets
│   ├── processed/              # Cleaned datasets
│   └── global_electronics.db   # SQLite database
├── visualizations/             # Generated charts and graphs
├── sql_queries/                # Business insight SQL queries
├── main.py                     # Main execution script
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## Key Features
- **Modular Architecture**: Clean, maintainable code following PEP-8 standards
- **Cross-Platform Compatibility**: Works on Windows, macOS, and Linux
- **Automated Pipeline**: End-to-end data processing and analysis
- **Business Intelligence**: SQL-based insights and reporting
- **Visualization**: Comprehensive charts and dashboards
- **Sample Data Generation**: Built-in sample data for testing

## Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/dataspark-global-electronics.git
cd dataspark-global-electronics
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Analysis
```bash
python main.py
```

## Workflow Execution

### Option 1: Complete Pipeline (Recommended)
```bash
# Run the complete analysis pipeline
python main.py
```

### Option 2: Individual Components
```bash
# Data processing only
from src.data_processor import DataProcessor
processor = DataProcessor()
processor.load_datasets()
processed_data = processor.process_all_datasets()

# Analysis only
from src.analyzer import DataAnalyzer
analyzer = DataAnalyzer()
analyzer.load_processed_data()
report = analyzer.generate_report()

# Database operations only
from src.database_manager import DatabaseManager
db = DatabaseManager()
db.create_tables()
insights = db.get_business_insights()
```

## Data Requirements

### Input Files (place in `data/raw/`)
- `customers.csv` - Customer demographics and information
- `products.csv` - Product catalog with pricing
- `sales.csv` - Transaction records
- `stores.csv` - Store locations and details
- `exchange_rates.csv` - Currency exchange rates

### Sample Data
If no data files are provided, the system automatically generates sample data for demonstration.

## Analysis Components

### 📊 Customer Analysis
- Demographic distribution (gender, age, location)
- Purchase behavior patterns
- Geographic segmentation
- Customer lifetime value

### 💰 Sales Analysis
- Revenue trends and seasonality
- Product performance metrics
- Order value analysis
- Currency impact assessment

### 📦 Product Analysis
- Category performance
- Profitability analysis
- Price optimization insights
- Inventory recommendations

### 🏪 Store Analysis
- Location performance
- Efficiency metrics
- Operational insights
- Expansion opportunities

## Key Business Questions Answered
1. Who are our top customers by purchase amount?
2. What are the monthly sales trends?
3. Which products perform best/worst?
4. How do stores perform by region?
5. How can we segment customers effectively?
6. What are seasonal sales patterns?
7. Which product categories are most profitable?
8. What demographic patterns drive purchases?
9. How do currency fluctuations impact sales?
10. Which stores are most efficient?

## Output Files
- **Processed Data**: `data/processed/*.csv`
- **Database**: `data/global_electronics.db`
- **Visualizations**: `visualizations/*.png`
- **Logs**: Console output with detailed execution info

## Technologies Used
- **Python 3.8+**: Core programming language
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib/seaborn**: Data visualization
- **sqlite3**: Database operations
- **pathlib**: Cross-platform file handling
- **logging**: Comprehensive logging system

## Code Quality Standards
- **PEP-8 Compliance**: All code follows Python style guidelines
- **Modular Design**: Separated concerns with clear interfaces
- **Error Handling**: Comprehensive exception management
- **Documentation**: Detailed docstrings and comments
- **Type Hints**: Enhanced code readability and IDE support

## Business Impact
This analysis enables Global Electronics to:
- 📈 Enhance customer satisfaction through targeted strategies
- 📦 Optimize inventory management
- 🔮 Improve sales forecasting accuracy
- 🎯 Guide product development decisions
- 🌍 Inform store expansion strategies
- 💰 Maximize revenue and profitability

## Contributing
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Demo Video
🎥 [Watch the demo video on LinkedIn](https://linkedin.com/in/yourprofile)

## Contact
- **Author**: Your Name
- **Email**: your.email@example.com
- **LinkedIn**: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)
- **GitHub**: [Your GitHub Profile](https://github.com/yourusername)

---

⭐ **Star this repository if you found it helpful!**