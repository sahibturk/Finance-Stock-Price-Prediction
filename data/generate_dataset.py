"""
generate_dataset.py
--------------------
Generates a realistic, simulated multi-stock daily OHLCV (Open, High, Low,
Close, Volume) dataset for 3 companies, mimicking real Indian stock market
data (NSE-style tickers), including:
  - Trading-day-only calendar (weekends excluded)
  - Random holiday gaps (missing dates), like real exchange data
  - Realistic price movement via Geometric Brownian Motion + mild trend/drift
  - Volume spikes correlated with volatility
  - A handful of missing values / data entry glitches (real-world messiness)

Run:
    python generate_dataset.py

Output:
    stock_prices_raw.csv
"""

import numpy as np
import pandas as pd

np.random.seed(7)

tickers_info = {
    "TCS":  {"start_price": 3500, "mu": 0.0006, "sigma": 0.016},
    "INFY": {"start_price": 1450, "mu": 0.0004, "sigma": 0.018},
    "RELIANCE": {"start_price": 2450, "mu": 0.0005, "sigma": 0.017},
}

start_date = "2022-01-03"
end_date = "2025-12-31"
all_dates = pd.bdate_range(start=start_date, end=end_date)  # business days only

# Simulate random exchange holidays (~2% of business days removed)
holiday_mask = np.random.rand(len(all_dates)) > 0.02
trading_days = all_dates[holiday_mask]

rows = []
for ticker, info in tickers_info.items():
    price = info["start_price"]
    mu, sigma = info["mu"], info["sigma"]

    for date in trading_days:
        # Daily return via Geometric Brownian Motion
        daily_return = np.random.normal(mu, sigma)
        # Occasional volatility shock (market events)
        if np.random.rand() < 0.01:
            daily_return += np.random.choice([-1, 1]) * np.random.uniform(0.05, 0.10)

        open_price = price
        close_price = round(open_price * (1 + daily_return), 2)
        intraday_vol = abs(daily_return) + np.random.uniform(0.002, 0.01)
        high_price = round(max(open_price, close_price) * (1 + intraday_vol / 2), 2)
        low_price = round(min(open_price, close_price) * (1 - intraday_vol / 2), 2)

        base_volume = {"TCS": 2_500_000, "INFY": 4_000_000, "RELIANCE": 6_500_000}[ticker]
        volume = int(base_volume * (1 + abs(daily_return) * 15) * np.random.uniform(0.7, 1.3))

        rows.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Ticker": ticker,
            "Open": round(open_price, 2),
            "High": high_price,
            "Low": low_price,
            "Close": close_price,
            "Volume": volume,
        })

        price = close_price  # next day's open = today's close

df = pd.DataFrame(rows)

# ---------- Inject real-world messiness ----------
# 1. A few missing Volume / High / Low values (data feed glitches)
for col, frac in [("Volume", 0.01), ("High", 0.005), ("Low", 0.005)]:
    idx = df.sample(frac=frac, random_state=11).index
    df.loc[idx, col] = np.nan

# 2. A few duplicate rows (common in merged/scraped feeds)
dupes = df.sample(n=20, random_state=12)
df = pd.concat([df, dupes], ignore_index=True)

# 3. Shuffle to simulate an unsorted raw export
df = df.sample(frac=1, random_state=13).reset_index(drop=True)

out_path = "stock_prices_raw.csv"
df.to_csv(out_path, index=False)
print(f"Generated {len(df)} rows across {len(tickers_info)} tickers -> {out_path}")
