Data Cleaning Rules

1. Select Required Columns

Keep only the fields needed for the clean cryptocurrency dataset.

2. Clean Text Columns

Remove extra spaces from symbol and name.

Convert symbol to uppercase.

3. Convert Data Types

Convert price, market cap, volume, and supply columns to numeric values.

Convert timestamps to UTC datetime format.

Invalid numeric values should become missing values.

4. Handle Missing Values

Remove rows where coin_id, price_usd, or extracted_at is missing.

Keep other missing values where appropriate.

5. Remove Invalid Prices

Remove rows where price_usd is zero or negative.

6. Remove Duplicate Records

Remove duplicates using coin_id and extracted_at.

7. Create Derived Columns

price_range_24h_pct: percentage difference between 24-hour high and low prices.

volume_to_mcap: 24-hour trading volume divided by market capitalisation.

8. Data Validation

Check for missing values.

Check for zero or negative prices.

Check for negative trading volumes.

Check for duplicate coin IDs within a snapshot.

Check timestamp formats.