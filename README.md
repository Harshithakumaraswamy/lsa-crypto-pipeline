
# Cryptocurrency Market Analysis

## Project Overview
This project focuses on collecting, processing, analyzing, and visualizing cryptocurrency market data using Python.

## Technologies Used
- Python
- Pandas
- Requests
- Streamlit
- Plotly
- CoinGecko API
- SQLite

## Project Structure
- `data/` – Stores project data.
- `src/` – Contains Python source code.
- `notebooks/` – Contains analysis notebooks.
- `.env` – Stores environment configuration.

## Environment Setup
1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Run the environment verification script using `python verify_setup.py`.

## Data Source
CoinGecko API

## How to Run

1. Activate the Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Run the environment check:

   `python verify_setup.py`

4. Extract cryptocurrency market data:

   `python src/extract.py`

5. Profile the extracted data:

   `python notebooks/profile_data.py`

## Database

SQLite is used to store cryptocurrency market data locally.

## Security

Never upload `.env` or your API key to GitHub. These files are excluded using `.gitignore`.

## Data Analysis

The project includes SQL and Python analysis to explore cryptocurrency market data.

- SQL queries are available in `sql/analysis_queries.sql`.
- Python analysis is available in `src/analysis.py`.
- Generated CSV reports are saved in the `reports/` folder:
  - `top_10_market_cap.csv`
  - `average_price.csv`
  - `highest_price.csv`
  - `lowest_price.csv`
- `reports/insights.md` summarises the key findings.

## Streamlit Dashboard

An interactive dashboard displays cryptocurrency market information, including:

- Total number of cryptocurrencies.
- Average and highest prices.
- Top 10 cryptocurrencies by price.
- Top 10 cryptocurrencies by market capitalisation.
- Cryptocurrency price comparison.
- Key market insights.

### Run the Dashboard

From the project root, activate the virtual environment and run:

```bash
streamlit run app/app.py
```

Open the local URL shown in the terminal to view the dashboard.

## Project Workflow

1. Extract cryptocurrency market data using the CoinGecko API.
2. Clean and transform the extracted data.
3. Load the processed data into SQLite.
4. Analyse the data using SQL and Python.
5. Generate CSV reports and market insights.
6. Display the results using a Streamlit dashboard.

## Testing

The Python analysis script and Streamlit dashboard were run locally and tested successfully.

