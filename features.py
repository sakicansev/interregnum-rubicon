import pandas as pd

def load_and_prepare():
    df = pd.read_csv('data/raw_prices.csv',
                     index_col='Datetime',
                     parse_dates=True)
    df = df.sort_index()
    df = df.ffill()
    return df

def build_features(df):
    features = pd.DataFrame(index=df.index)

    # Momentum: hourly returns for each crypto
    for col in ['BTC-USD', 'ETH-USD', 'SOL-USD', 'BZ=F']:
        features[f'{col}_return'] = df[col].pct_change()

    # Rolling volatility: 24-hour window
    for col in ['BTC-USD', 'ETH-USD', 'SOL-USD']:
        features[f'{col}_vol24'] = (
            df[col].pct_change().rolling(24).std()
        )

    # Momentum over longer windows
    for col in ['BTC-USD', 'ETH-USD']:
        features[f'{col}_mom6'] = df[col].pct_change(6)
        features[f'{col}_mom24'] = df[col].pct_change(24)

    # Target: BTC direction next hour
    features['target'] = (
        df['BTC-USD'].shift(-1) > df['BTC-USD']
    ).astype(int)

    features = features.dropna()
    return features

if __name__ == '__main__':
    df = load_and_prepare()
    features = build_features(df)
    print(features.shape)
    print(features.head())
    print(features['target'].value_counts())