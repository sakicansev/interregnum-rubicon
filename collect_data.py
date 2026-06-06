import yfinance as yf
import pandas as pd
from datetime import datetime

START_DATE = '2026-02-28'
END_DATE = datetime.today().strftime('%Y-%m-%d')

ASSETS = {
    'crypto': ['BTC-USD', 'ETH-USD', 'SOL-USD', 'LINK-USD',
               'AVAX-USD', 'DOT-USD', 'USDC-USD', 'ADA-USD',
               'ALGO-USD', 'POL28321-USD'],
    'us_equities': ['SPY', 'QQQ'],
    'eu_equities': ['FEZ'],
    'safe_havens': ['GLD', 'SLV'],
    'energy': ['BZ=F', 'NG=F'],
    'turkey': ['XU100.IS', 'TRY=X'],
    'bonds': ['^TNX']
}

ALL_TICKETS = [t for group in ASSETS.values() for t in group]

def collect_hourly():
    print(f"Collect houtly data from {START_DATE} to {END_DATE}...")
    raw = yf.download(
        tickers=ALL_TICKETS,
        start=START_DATE,
        end=END_DATE,
        interval='1h',
        auto_adjust=True
    )
    close = raw['Close']
    close.index = pd.to_datetime(close.index, utc=True)
    close.to_csv('data/raw_prices.csv')
    print(f"Saved {len(close)} rows x {len(close.columns)} assets")
    print(close.tail(3))

if __name__ == '__main__':
    import os
    os.makedirs('data', exist_ok=True)
    collect_hourly()