# Data Dictionary: `/coins/markets` (CoinGecko)

## Field Definitions

| Source field | Clean name (Week 2) | Type | Nullable? | Example | Description | Keep? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `id` | `coin_id` | string | No | `bitcoin` | CoinGecko's unique coin identifier | Yes |
| `symbol` | `symbol` | string | No | `btc` | Ticker symbol (convert to upper case) | Yes |
| `name` | `name` | string | No | `Bitcoin` | Display name | Yes |
| `current_price` | `price_usd` | float | No | `47603.00` | Current cryptocurrency price in USD | Yes |
| `market_cap` | `market_cap_usd` | float | No | `957978086466` | Total market value of the cryptocurrency in USD | Yes |
| `market_cap_rank` | `market_cap_rank` | int | No | `1` | Cryptocurrency ranking by market capitalisation | Yes |
| `total_volume` | `volume_24h_usd` | float | No | `27223610000` | Total trading volume over the last 24 hours in USD | Yes |
| `high_24h` | `high_24h_usd` | float | No | `47565.00` | Highest price over the last 24 hours | Yes |
| `low_24h` | `low_24h_usd` | float | No | `45677.00` | Lowest price over the last 24 hours | Yes |
| `price_change_percentage_24h` | `pct_change_24h` | float | No | `1.97351` | Percentage price change over the last 24 hours | Yes |
| `circulating_supply` | `circulating_supply` | float | No | `20124190.625` | Number of coins currently circulating | Yes |
| `max_supply` | — | float | Yes | `21000000.0` | Maximum possible supply of a cryptocurrency; missing for some coins | No |
| `roi` | — | object (nested) | Yes | `null` or ROI object | Return-on-investment information containing times, currency and percentage | No |
| `last_updated` | `last_updated` | ISO timestamp | No | `2026-12-12T04:49:48.000Z` | Time when CoinGecko last updated the market data | Yes |
| *(added by us)* `extracted_at` | `extracted_at` | ISO timestamp | No | `2026-12-12T04:07:14.617589+00:00` | When our pipeline captured the snapshot | Yes |

## Questions to Answer

### 1. What is the grain of the data?

One row represents one cryptocurrency at one particular snapshot time.

### 2. Which combination of columns uniquely identifies a row across many snapshots?

The combination of `coin_id` and `extracted_at` uniquely identifies a cryptocurrency record across different snapshots.

### 3. Which fields would you drop, and why?

I would drop `max_supply` and `roi` from the initial clean dataset.

- `max_supply`: 49 out of 100 records had missing values in the latest snapshot.
- `roi`: 91 out of 100 records had missing values, and the field contains nested information that requires additional processing.

The other selected fields are useful for cryptocurrency market analysis and will be retained.

## Data Quality Summary

- Snapshot files collected: 7 (at the time of initial profiling).
- Records per snapshot: 100.
- Total records across these 7 snapshots: 700.
- Number of columns in the latest snapshot: 26.
- Missing values in `max_supply`: 49.
- Missing values in `roi`: 91.
- All other columns: 0 missing values in the latest snapshot.

