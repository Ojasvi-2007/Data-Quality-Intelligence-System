# Data Quality Intelligence System


![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-green)
![NumPy](https://img.shields.io/badge/NumPy-Numerical_Computing-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)

A modular Python-based data quality assessment tool built using Pandas and NumPy that automatically profiles datasets, detects data quality issues, calculates a quality score, and generates professional reports.

## Project Overview

Data quality is one of the most critical aspects of data analytics, data science, and machine learning. Poor-quality data can lead to inaccurate insights, biased models, and incorrect business decisions.

The Data Quality Intelligence System helps identify common data quality issues before data is used for analysis. The system evaluates datasets by detecting:

Missing Values
Duplicate Records
Outliers
Data Types
Dataset Structure

It then generates a comprehensive report and assigns an overall quality score.

## Features
Dataset Profiling
Total Rows
Total Columns
Column Names
Data Types
Missing Value Analysis
Total Missing Values
Missing Value Percentage
Column-wise Missing Value Detection
Duplicate Analysis
Duplicate Row Detection
Duplicate Percentage Calculation
Outlier Detection

Uses the Interquartile Range (IQR) method to identify outliers.

## Detects:

Lower Bound
Upper Bound
Outlier Count
Outlier Percentage
Data Quality Scoring

## Generates:

Quality Score (0–100)
Grade (A–F)
Automated Report Generation

## Produces a structured report containing:

Dataset Overview
Quality Metrics
Executive Summary

Reports are automatically saved for future reference.

Technologies Used
Technology	Purpose
Python	Core Programming Language
Pandas	Data Analysis and Manipulation
NumPy	Numerical Computations
Git	Version Control
GitHub	Project Hosting

## Project Structure

```text
Data_Quality_Intelligence_System
│
├── app.py                     # Main application entry point
│
├── data/
│   ├── employees.csv          # Sample dataset
│   └── employees_large.csv    # Large testing dataset
│
├── reports/
│   └── report.txt             # Generated quality report
│
├── src/
│   ├── loader.py              # Dataset loading
│   ├── profiler.py            # Dataset profiling
│   ├── missing_analysis.py    # Missing value analysis
│   ├── duplicate_analysis.py  # Duplicate detection
│   ├── outlier_analysis.py    # IQR-based outlier detection
│   ├── scorer.py              # Quality score calculation
│   └── report_generator.py    # Report generation
│
├── requirements.txt
├── README.md
└── .gitignore
```

## System Workflow

```text
                ┌──────────────┐
                │ CSV Dataset  │
                └──────┬───────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Dataset Loader  │
              └──────┬──────────┘
                     │
                     ▼
            ┌───────────────────┐
            │ Data Profiling    │
            └──────┬────────────┘
                   │
       ┌───────────┼───────────┐
       ▼           ▼           ▼
 ┌─────────┐ ┌─────────┐ ┌─────────┐
 │ Missing │ │Duplicate│ │Outlier  │
 │ Analysis│ │Analysis │ │Analysis │
 └────┬────┘ └────┬────┘ └────┬────┘
      └───────────┼───────────┘
                  ▼
       ┌──────────────────────┐
       │ Quality Score Engine │
       └──────────┬───────────┘
                  ▼
       ┌──────────────────────┐
       │ Report Generation    │
       └──────────┬───────────┘
                  ▼
       ┌──────────────────────┐
       │ Final Quality Report │
       └──────────────────────┘
```

## Future Improvements

Planned enhancements:

Streamlit Dashboard
Interactive Charts
PDF Report Export
Excel Report Export
Automated Data Cleaning Suggestions
Advanced Quality Metrics
Multi-Dataset Support
Machine Learning-Based Anomaly Detection 

## Why This Project Matters

Data professionals spend a significant amount of time cleaning and validating data before analysis. This project simulates a real-world data quality assessment workflow and demonstrates how Python, Pandas, and NumPy can be used to automate repetitive quality checks.

## Author

Ojasvi Kumar

Built as a portfolio project to demonstrate practical skills in:

Python
Pandas
NumPy
Data Analysis
Data Quality Assessment
Software Project Structuring 

## License

This project is available for educational and portfolio purposes.

⭐ If you found this project useful, consider giving the repository a star.