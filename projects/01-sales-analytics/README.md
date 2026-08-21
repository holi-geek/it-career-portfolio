# Project 01: Sales & Business Analytics Dashboard

## Overview
An end-to-end sales performance analytics pipeline built to analyze retail transactions, uncover revenue drivers, and provide actionable business intelligence recommendations.

## Business Problem
Retail management needed visibility into 2025 transactional data to answer critical questions:
- What are total sales and monthly revenue trajectories?
- Which products generate the highest revenue and warrant inventory focus?
- Which regional markets outperform others?

## Dataset & Architecture
- **Source:** Generated synthetic transactional retail dataset (5,000 rows).
- **Tech Stack:** Python (Pandas, Matplotlib, Seaborn), SQLite, SQL.
- **Pipeline:** Raw CSV → Pandas Cleaning/EDA → SQLite Relational Storage → SQL Aggregations → Automated Visual Reporting.

## Key Insights & Findings
- **Total Annual Revenue:** ~$2,432,516 across 2025.
- **Top Revenue Drivers:** Laptops (~$770k) and Smartphones (~$427k) dominate overall sales.
- **Regional Performance:** Nairobi is the leading market, capturing over 40% of total regional revenue ($1.01M).
- **Monthly Trends:** Steady revenue growth peaking mid-year around May ($226k).

## Visualizations
### Monthly Revenue Trend
![Monthly Trend](screenshots/monthly_trend.png)

### Top 5 Products by Revenue
![Top Products](screenshots/top_products.png)

## How to Run
1. Clone the repository.
2. Install dependencies: `pip install -pandas numpy matplotlib seaborn`
3. Generate dataset: `python generate_data.py`
4. Run analysis script: `python src/eda.py`
5. Generate charts: `python src/visualize.py`