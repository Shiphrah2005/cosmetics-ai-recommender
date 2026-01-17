# 💄 AI-Powered Cosmetic Product Recommendation System

## Overview
This project is an end-to-end Data Science and AI application that analyzes cosmetic product data and provides personalized recommendations based on user preferences.

## Features
- Exploratory Data Analysis (EDA)
- Rating vs Popularity Analysis
- Brand-Level Insights
- Budget vs Luxury Classification
- AI-based Product Recommendation System
- Interactive Streamlit Web Application

## Tech Stack
- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Streamlit

## Recommendation Logic
Products are ranked using a weighted scoring mechanism combining:
- User Ratings (70%)
- Normalized Popularity (30%)

## Use Cases
- Category-based recommendations
- Budget vs Luxury product suggestions
- Brand-specific product discovery

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py

