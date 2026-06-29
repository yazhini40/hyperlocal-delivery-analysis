# Hyperlocal Delivery & Operations Analysis

## Project Overview
End-to-end data analysis project simulating hyperlocal delivery operations (similar to Zepto/Blinkit) using the Brazilian Olist E-commerce dataset. Built a full pipeline from raw data to executive dashboard.

## Tools Used
- **Python (Pandas)** — Data cleaning & preparation
- **MySQL** — Database storage & advanced queries
- **Power BI** — Operational dashboard
- **Excel** — Executive summary & pivot tables

## Dataset
- Source: [Brazilian E-commerce Olist Dataset - Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- 99,441 raw orders cleaned down to 91,906 delivered orders

## Key Findings
- Peak ordering hour is **4PM** — highest order volume of the day
- Average delivery time is **12.5 days** across all states
- **SLA breach rate of 4.48%** — 4,117 late deliveries
- PI and MA states have highest late delivery rate (**8%+**)
- São Paulo cities are fastest — averaging **6-7 days** delivery
- Total estimated financial impact of delays: **₹2,05,850**

## Project Steps

### Step 1 — Python Data Cleaning
- Loaded 4 CSV files from Olist dataset
- Removed cancelled and undelivered orders
- Calculated delivery time in hours
- Flagged late deliveries vs estimated delivery date
- Removed anomalies (delivery time > 30 days)
- Merged customer and payment data
- Exported clean CSV with 91,906 rows and 16 columns

### Step 2 — MySQL Queries
- Imported clean CSV into MySQL database
- Written 4 business queries:
  1. Busiest order hours
  2. Average delivery time by city
  3. SLA breach rate by state
  4. Top spending customers using CTEs

### Step 3 — Power BI Dashboard
- Connected Power BI to MySQL database
- Built 5 visuals:
  - Total Orders KPI card
  - Avg Delivery Hours KPI card
  - SLA Breach Rate KPI card
  - Line chart — Peak order hours
  - Bar chart — Avg delivery time by state
  - Map — City level delivery hot zones

### Step 4 — Excel Executive Summary
- Exported state-wise summary from MySQL
- Built Pivot Table for state level analysis
- Added delay cost column (₹50 per late order)
- Created executive summary sheet with key findings

## Project Structure
hyperlocal-delivery-analysis/
├── data/
│   ├── clean_orders.csv
│   └── state_summary.csv
├── notebooks/
│   └── 01_data_cleaning.py
├── executive_summary.xlsx
└── README.md

## Business Impact
This analysis helps operations teams identify high-risk delivery zones, optimize staffing during peak hours, and quantify the financial cost of SLA breaches.