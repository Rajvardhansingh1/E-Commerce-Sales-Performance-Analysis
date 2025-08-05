# E-Commerce-Sales-Performance-Analysis

This project presents a complete sales analysis pipeline using Power BI to visualize and explore e-commerce transaction data. The dashboard provides interactive insights into revenue trends, top products, customer behavior, and return patterns, enabling data-driven decision-making.

# Project Overview

- **Objective**: Build an interactive Power BI dashboard to analyze total sales, revenue trends, product performance, and returns from historical e-commerce data.
- **Dataset**: Public dataset with ~500,000 transactions from a UK-based online retail store.
- **Tool Used**: Power BI Desktop, Python (for preprocessing), MySQL (for SQL-based analysis)

# Tools & Technologies

- **Power BI Desktop** – for visualization and interactivity
- **Python (Pandas)** – for data cleaning and transformation
- **MySQL / SQLite** – for analytical SQL queries
- **Excel (optional)** – for early prototyping

# Data Cleaning Steps

Data was preprocessed using Python and SQL to:
- Remove nulls and invalid values
- Parse and convert `InvoiceDate` to proper `datetime` format
- Add calculated fields:
  - `Year`, `Month`, `Hour` (from `InvoiceDate`)
  - `TotalPrice` = `UnitPrice × Quantity`
  - `IsReturn` = 1 if `Quantity < 0`, else 0

Cleaned data was exported to CSV and/or stored in MySQL for use in Power BI.


# Dashboard Features

# 1. KPI Cards
- Total Revenue
- Total Orders
- Unique Customers
- Average Order Value (AOV)

# 2. Visuals
- **Line Chart**: Revenue trend over time (Year/Month)
- **Bar Charts**:
  - Top 10 products by revenue
  - Revenue by hour of day
  - Most returned products
- **Pie/Donut Chart**: Revenue by country (optional)

# 3. Slicers (Filters)
- Year
- Country
- Product Description
- CustomerID

---

# Folder Structure

Sales_Analysis/
│
├── data/
│ ├── online_retail_clean.csv
│
├── notebooks/
│ ├── data_cleaning.ipynb
│ └── sql_queries.sql
│
├── dashboards/
│ ├── sales_analysis_dashboard.pbix
│ 
│
├── README.md


## Sample Visual

![Power BI Dashboard Screenshot](sampleVisuals.png)

---

## How to Run

1. Clone this repo or download files
2. Open Power BI Desktop
3. Load the `sales_analysis_dashboard.pbix` file
4. Refresh data source or point to your local CSV/MySQL
5. Explore the interactive visuals


##  Learnings

- Hands-on practice with Power BI dashboard design
- Writing DAX for KPIs and measures
- End-to-end pipeline from Python → SQL → Power BI
- Using slicers for interactive filtering

## Credits

- Dataset from [Kaggle - E-Commerce Data](https://www.kaggle.com/datasets/carrie1/ecommerce-data)
- Dashboard design inspired by Microsoft Fabric layout principles

## Future Enhancements

- Add YoY growth metrics
- Integrate with live SQL data source
- Embed dashboard in a web app (using Power BI Service)

## Author

**Rajvardhan Singh**  
Email: singh.rajvardhan.it@gmail.com  
GitHub: [@Rajvardhansingh1](https://github.com/Rajvardhansingh1)

---