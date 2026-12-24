-- 2. Count the number of unique cryptocurrencies
SELECT COUNT(DISTINCT coin_id) AS unique_cryptocurrencies
FROM crypto_prices;
-- 3. Find the highest and lowest cryptocurrency prices
SELECT
    MAX(current_price) AS highest_price,
    MIN(current_price) AS lowest_price
FROM crypto_prices;
-- 4. Find the top 10 cryptocurrencies by market capitalization
SELECT coin_id, market_cap
FROM crypto_prices
ORDER BY market_cap DESC
LIMIT 10;
-- 5. Calculate the average cryptocurrency price
SELECT AVG(price_usd) AS average_price
FROM crypto_prices;
-- 6. Find the most expensive cryptocurrency
SELECT coin_id, price_usd
FROM crypto_prices
ORDER BY price_usd DESC
LIMIT 1;
-- 7. Find the cheapest cryptocurrency
SELECT coin_id, price_usd
FROM crypto_prices
ORDER BY price_usd ASC
LIMIT 1;
-- 8. Count cryptocurrencies by symbol
SELECT symbol, COUNT(*) AS total
FROM crypto_prices
GROUP BY symbol
ORDER BY total DESC;