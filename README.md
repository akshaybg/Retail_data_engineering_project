# Retail Data Engineering Project

## Project Overview

This project demonstrates an end-to-end Data Engineering workflow using a retail dataset. The objective is to ingest, clean, transform, validate, and analyze retail transaction data to generate business insights and interactive dashboards.

The project follows the ETL (Extract, Transform, Load) approach and includes data profiling, data cleaning, KPI generation, and dashboard reporting.

---

## Business Problem

Retail organizations generate large volumes of transactional data. However, raw data often contains missing values, duplicates, inconsistent formats, and data quality issues.

The goal of this project is to:

* Consolidate retail data from multiple sources
* Improve data quality through cleaning and validation
* Generate business-ready datasets
* Create meaningful KPIs
* Enable data-driven decision-making through dashboards

---

## Dataset Information

### Source Files

* retail_data1.xlsx
* retail_data2.xlsx
* product_details.xlsx

### Key Attributes

* Transaction ID
* Customer Information
* Product Information
* Category
* Price
* Quantity
* Discount
* Payment Method
* Payment Status
* Purchase Location
* City
* Transaction Date

---

## Project Architecture

Raw Data Files
↓
Data Ingestion
↓
Data Profiling
↓
Data Cleaning
↓
Data Transformation
↓
Data Validation
↓
Curated Dataset
↓
KPI Generation
↓
Power BI Dashboard

---

## Data Engineering Workflow

### 1. Data Profiling

Performed exploratory analysis to identify:

* Missing values
* Duplicate records
* Data type inconsistencies
* Category variations
* Data quality issues

### 2. Data Cleaning

Implemented:

* Duplicate removal
* Missing value handling
* Category standardization
* Product name normalization
* Date format standardization

### 3. Data Transformation

Performed:

* Dataset merging
* Revenue calculations
* KPI generation
* Business metric creation

Generated columns:

* Gross Sales
* Net Sales
* Year
* Month
* Quarter

### 4. Data Validation

Validation checks include:

* Unique Transaction IDs
* Non-null critical fields
* Valid price values
* Valid discount ranges
* Payment status verification

---

## Key Performance Indicators (KPIs)

### Sales KPIs

* Total Revenue
* Total Transactions
* Average Order Value
* Revenue by Category

### Customer KPIs

* Total Customers
* Top Customers
* Customer Purchase Analysis

### Product KPIs

* Top Selling Products
* Top Categories

### Location KPIs

* Revenue by City
* Online vs Offline Sales

---

## Repository Structure

Retail_Data_Engineering_Project/

├── retail_data1.xlsx

├── retail_data2.xlsx

├── product_details.xlsx

├── data_profiling.py

├── data_cleaning.py

├── data_transformation.py

├── kpi_generation.py

├── seperate_sheets.py

├── cleaned_retail.csv

├── curated_data.csv

├── revenue_by_category.csv

├── dashboard/

│ └── Retail_Dashboard.pbix

├── docs/

│ └── Project_Documentation.docx

└── README.md

---

## Technologies Used

* Python
* Pandas
* NumPy
* OpenPyXL
* Power BI
* Git
* GitHub

---

## Business Insights

Examples of insights generated:

* Top-performing product categories
* Revenue trends over time
* Most profitable cities
* Preferred payment methods
* Online vs Offline purchase behavior
* Customer purchasing patterns

---

## How to Run

### Clone Repository

```bash
git clone <repository-url>
cd Retail_Data_Engineering_Project
```

### Install Dependencies

```bash
pip install pandas numpy openpyxl
```

### Run Scripts

```bash
python data_profiling.py
python data_cleaning.py
python data_transformation.py
python kpi_generation.py
```

---

## Dashboard

The Power BI dashboard provides:

* Executive Summary
* Product Analysis
* Customer Analysis
* Sales Trends
* Location Analysis
* Interactive Filters

---

## Future Enhancements

* Cloud-based data pipeline deployment
* Automated scheduling using Airflow
* Data warehouse integration
* Real-time analytics
* Advanced customer segmentation

---

## Author

Akshay B G

Retail Data Engineering Project
