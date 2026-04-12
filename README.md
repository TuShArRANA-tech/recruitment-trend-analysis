---
title: Recruitment Trend Analysis
emoji: 🏙️
colorFrom: green
colorTo: blue
sdk: streamlit
sdk_version: 1.31.0
app_file: app.py
pinned: false
license: apache-2.0
---

# Recruitment Trend Analysis Dashboard

A professional analytics dashboard built with Python, Streamlit, and Scikit-learn to analyze hiring patterns and predict candidate displacement.

## Features
- **Recruitment Overview**: High-level KPIs and geospatial distribution.
- **Hiring Patterns**: Company-specific demographics and education analysis.
- **Skills Demand**: In-depth look at experience levels and training intensity.
- **Predictive AI**: Random Forest model to identify candidates likely to seek job changes.

## Running Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   streamlit run app.py
   ```

## Tech Stack
- **Dashboard**: Streamlit
- **Visualization**: Plotly
- **Database**: SQLite
- **Machine Learning**: Scikit-learn (Random Forest)
- **Exporting**: Kaleido (PNG)
