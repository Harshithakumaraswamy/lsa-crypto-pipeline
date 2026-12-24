import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# Database location
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "crypto.db"

# Page configuration
st.set_page_config(
    page_title="Cryptocurrency Market Dashboard",
    layout="wide"
)
# Load cryptocurrency data
@st.cache_data
def load_data():
    connection = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM crypto_prices", connection)
    connection.close()
    return df
# Dashboard title
st.title("Cryptocurrency Market Analysis Dashboard")
st.write("Explore cryptocurrency prices and market trends.")

# Load data
df = load_data()

if df.empty:
    st.warning("No cryptocurrency data found in the database.")
    st.stop()
# Display key metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Cryptocurrencies", df["coin_id"].nunique())
col2.metric("Average Price (USD)", f"${df['price_usd'].mean():,.2f}")
col3.metric("Highest Price (USD)", f"${df['price_usd'].max():,.2f}")
# Top 10 cryptocurrencies by price
st.subheader("Top 10 Cryptocurrencies by Price")

top_10 = df.nlargest(10, "price_usd")

st.bar_chart(
    top_10.set_index("coin_id")["price_usd"]
)
# Top 10 cryptocurrencies by market capitalization
st.subheader("Top 10 Cryptocurrencies by Market Capitalization")

top_market_cap = df.nlargest(10, "market_cap")

st.bar_chart(
    top_market_cap.set_index("coin_id")["market_cap"]
)
# Cryptocurrency price comparison
st.subheader("Cryptocurrency Price Comparison")

st.dataframe(
    df[["coin_id", "symbol", "price_usd", "market_cap"]]
    .sort_values("market_cap", ascending=False)
    .head(10),
    width="stretch"
)
# Market insights
st.subheader("Market Insights")

most_expensive = df.loc[df["price_usd"].idxmax(), "coin_id"]
cheapest = df.loc[df["price_usd"].idxmin(), "coin_id"]
top_market_coin = df.loc[df["market_cap"].idxmax(), "coin_id"]

st.write(f"**Most expensive cryptocurrency:** {most_expensive}")
st.write(f"**Lowest priced cryptocurrency:** {cheapest}")
st.write(f"**Largest market capitalisation:** {top_market_coin}")