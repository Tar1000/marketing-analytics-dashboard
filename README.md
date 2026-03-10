# Marketing Analytics Dashboard

A Python + Streamlit marketing analytics dashboard for tracking campaign performance, conversions, engagement, spend, revenue, and decision-ready KPIs.

## Features

- Multipage Streamlit dashboard
- Centralized campaign and channel performance metrics
- KPI cards for impressions, clicks, conversions, spend, revenue, CTR, CPA, and ROAS
- Trend analysis for revenue and engagement
- Conversion funnel view
- Target comparison report by campaign
- Sample dataset included for quick testing
- Modular Python structure for easy expansion

## Project Structure

```bash
marketing-analytics-dashboard/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── assets/
├── config/
├── data/
├── notebooks/
├── dashboard/
├── pages/
├── src/
├── utils/
└── tests/
```

## Installation

### 1. Create and activate a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## Pages

- **Overview**: executive summary and recent performance
- **Campaign Performance**: campaign-level revenue, conversions, spend
- **Conversions**: funnel and conversion rate analysis
- **Engagement Analysis**: engagement trends and channel mix
- **KPI Report**: target comparison and CSV export

## Data Columns

The sample dataset includes:

- `date`
- `campaign_name`
- `channel`
- `impressions`
- `clicks`
- `engagements`
- `conversions`
- `spend`
- `revenue`

## Suggested Improvements

- Add database support (PostgreSQL or MySQL)
- Add authentication and role-based access
- Connect to Google Analytics / Meta Ads / Google Ads APIs
- Add upload page for CSV or Excel files
- Add forecast models using Python
- Deploy on Streamlit Community Cloud or Render

## Run Tests

```bash
pytest
```

## Portfolio Project Description

**Marketing Analytics Dashboard**  
Designed and developed an interactive marketing analytics dashboard using **Streamlit** to monitor campaign performance, conversions, engagement, and decision-ready KPIs for clearer reporting and optimization.

- Centralized campaign and performance metrics in a single interactive dashboard
- Improved reporting clarity with real-time visualizations and simplified KPI tracking
- Enabled more data-driven marketing reviews through dynamic insights and performance monitoring

**Tools:** Python, Streamlit, Pandas, Plotly, Marketing KPIs
