# 📈 Real-World Data Project — Finance Domain
### Stock Price Analysis & Next-Day Closing Price Prediction

Internship task submission: work on a domain-specific dataset (Finance) for applied learning — perform end-to-end data analysis and prediction, present findings with visualizations and conclusions.

## 📁 Project Structure

```
stock-price-analysis-prediction/
├── README.md
├── requirements.txt
├── data/
│   ├── generate_dataset.py         # Script used to generate the simulated raw dataset
│   └── stock_prices_raw.csv        # Simulated real-world daily OHLCV stock data (3 tickers, 4 years)
└── notebooks/
    └── Stock_Price_Analysis_Prediction.ipynb   # Main end-to-end notebook (fully executed with outputs)
```

## 🎯 Objective

- Choose a domain-specific dataset → **Finance: daily stock prices** (TCS, INFY, RELIANCE)
- Perform end-to-end data analysis **and** prediction (next-day closing price)
- Present findings with visualizations and conclusions
- Apply core data science skills (cleaning, EDA, feature engineering, modeling, evaluation) in a real-world context

## 🗂️ About the Dataset

`stock_prices_raw.csv` is a **synthetically generated but realistic** daily OHLCV (Open, High, Low, Close, Volume) dataset for 3 NSE-style tickers over **2022–2025 (~3,000 rows)**, built using Geometric Brownian Motion with realistic drift, volatility, and occasional volatility shocks (simulating market events) — so it behaves statistically like real stock data.

Like real market data feeds, it also includes:
- Missing values in `High`, `Low`, `Volume` (data feed glitches)
- Duplicate rows
- An unsorted raw export (dates not in order)

**Columns:** `Date`, `Ticker`, `Open`, `High`, `Low`, `Close`, `Volume`

The dataset can be regenerated any time by running `data/generate_dataset.py`.

## 🔬 Analysis & Modeling Workflow (Notebook)

1. **Data Loading**
2. **Data Quality Check & Cleaning** — duplicates, missing values (forward/backward fill within each ticker), chronological sorting
3. **Exploratory Data Analysis** — price trends, daily return distributions, volatility comparison, inter-stock correlation, volume patterns
4. **Feature Engineering** — moving averages (MA5/10/20), rolling volatility, momentum, lag features, high-low spread
5. **Time-Based Train-Test Split** — earliest 80% for training, most recent 20% for testing (no data leakage, unlike a random split)
6. **Model Building** — Linear Regression (baseline) vs Random Forest Regressor, predicting next-day closing price
7. **Model Evaluation** — MAE, RMSE, R², MAPE; actual vs predicted plots per stock; feature importance
8. **Findings & Conclusions** — including honest limitations of the approach

## 🛠️ Tech Stack

- Python 3
- Pandas, NumPy — data manipulation & time-series handling
- Matplotlib, Seaborn — visualization
- Scikit-learn — Linear Regression, Random Forest, evaluation metrics
- Jupyter Notebook

## ▶️ How to Run

```bash
# 1. Clone this repository
git clone <your-repo-url>
cd stock-price-analysis-prediction

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Regenerate the dataset
python data/generate_dataset.py

# 5. Launch Jupyter and open the notebook
jupyter notebook notebooks/Stock_Price_Analysis_Prediction.ipynb
```

The notebook in this repo is already fully executed — all charts, tables, and model outputs are visible directly on GitHub without needing to re-run anything.

## 📌 Key Findings (Summary)

- Yesterday's closing price and short-term moving averages (MA5, MA10) are by far the strongest predictors of tomorrow's close — real stock prices are heavily autocorrelated in the short term.
- Random Forest slightly outperforms Linear Regression (lower RMSE/MAPE), pointing to mild non-linear interactions between volatility and momentum.
- TCS and RELIANCE returns show moderate positive correlation; INFY moves more independently — relevant for diversification.
- INFY shows the highest annualized volatility among the three stocks.

Full metrics, charts, and a detailed discussion (including limitations of predicting absolute price vs. returns/direction) are in the notebook's **Findings & Conclusions** section.

## 👤 Author

Prepared as part of internship real-world data project submission.
