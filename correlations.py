import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/raw_prices.csv', index_col='Datetime', parse_dates=True)
returns = df.pct_change().dropna(how='all')
corr = returns.corr()

ordered = [
    'BTC-USD', 'ETH-USD', 'SOL-USD', 'ADA-USD', 'AVAX-USD',
    'DOT-USD', 'LINK-USD', 'ALGO-USD', 'POL28321-USD',
    'SPY', 'QQQ', 'FEZ',
    'GLD', 'SLV',
    'BZ=F', 'NG=F',
    'TRY=X', 'USDC-USD'
]

corr_ordered = corr.loc[ordered, ordered]

plt.figure(figsize=(16, 13))
sns.heatmap(
    corr_ordered,
    annot=True,
    fmt='.2f',
    cmap='RdYlGn',
    center=0,
    vmin=-1,
    vmax=1,
    linewidths=0.5,
    annot_kws={'size': 7},
    square=True
)

plt.title('Interregnum-Rubicon: Cross-Asset Correlation Matrix\nFeb 28 – Jun 6, 2026', fontsize=14)
plt.xticks(rotation=45, ha='right', fontsize=8)
plt.yticks(rotation=0, fontsize=8)
plt.tight_layout()
plt.savefig('data/correlation_matrix.png', dpi=200, bbox_inches='tight')
print("Saved")