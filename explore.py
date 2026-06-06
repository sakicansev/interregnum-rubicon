import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/raw_prices.csv', index_col='Datetime', parse_dates=True)

normalized = df.div(df.ffill().bfill().iloc[0]) * 100

fig, axes = plt.subplots(4, 1, figsize=(14, 16), sharex=True)

groups = {
    'Crypto (BTC, ETH, SOL)': ['BTC-USD', 'ETH-USD', 'SOL-USD'],
    'Equities SPY, QQQ, FEZ': ['SPY', 'QQQ', 'FEZ'],
    'Safe Havens (GLD, SLV)':['GLD', 'SLV'],
    'Energy & Bonds (BZ=F, NG=F, ^TNX)': ['BZ=F', 'NG=F', '^TNX',]
}

for ax, (title, tickers) in zip(axes, groups.items()):
    for ticker in tickers:
        ax.plot(normalized[ticker].dropna(), label=ticker)
    ax.axhline(100, color='gray', linestyle='--', linewidth=0.8)
    ax.set_title(title)
    ax.legend(loc='upper left')
    ax.set_ylabel('Indexed (Feb 28 = 100)')

plt.suptitle('Interregnum-Rubicon: Asset Performance Since Feb 28, 2026', fontsize=14)
plt.tight_layout()
plt.savefig('data/crisis_overview.png', dpi=150)
print("Saved crisis_overview.png")