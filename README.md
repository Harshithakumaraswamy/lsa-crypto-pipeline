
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
