# Diwali Sales Analysis Dashboard

## Files
- `app.py` — Streamlit dashboard
- `Diwali_Sales_Data.csv` — source dataset
- `requirements.txt` — required Python packages

## Run locally

1. Extract this ZIP folder.
2. Open Command Prompt or Anaconda Prompt in the extracted folder.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Run the dashboard:

   `streamlit run app.py`

The dashboard opens in your browser. The default dataset is included, so no separate upload is required.

## Data preparation
The app follows the notebook's cleaning steps:
- Drops `Status` and `unnamed1` columns when present
- Removes duplicate rows
- Converts `Amount` to numeric
- Removes rows with missing `Amount`

Sidebar filters let you explore the dashboard by gender, age group, state, zone, occupation, and product category.
