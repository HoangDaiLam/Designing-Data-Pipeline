import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import folium
import warnings
warnings.filterwarnings('ignore')

# ── Change this path to match your CSV file
CSV_PATH = 'NY-House-Dataset.csv'


# ─── 1. Load & inspect
print('=' * 60)
print('1. LOADING DATA')
print('=' * 60)

df = pd.read_csv(CSV_PATH)
print(f'Shape: {df.shape}')
print(f'Columns: {list(df.columns)}')
print(df.head())


# ─── 2. Clean & filter
print('\n' + '=' * 60)
print('2. CLEANING & FILTERING')
print('=' * 60)

df = df.dropna(subset=['PRICE', 'PROPERTYSQFT', 'LATITUDE', 'LONGITUDE'])

for col in ['PRICE', 'PROPERTYSQFT', 'LATITUDE', 'LONGITUDE']:
    df[col] = pd.to_numeric(df[col], errors='coerce')
df = df.dropna(subset=['PRICE', 'PROPERTYSQFT', 'LATITUDE', 'LONGITUDE'])

# Remove zero sqft to avoid division-by-zero
df = df[df['PROPERTYSQFT'] > 0]

# Compute price per square foot
df['PRICE_PER_SQFT'] = df['PRICE'] / df['PROPERTYSQFT']

# Filter to NYC bounding box
df = df[
    (df['LATITUDE'].between(40.4, 41.0)) &
    (df['LONGITUDE'].between(-74.3, -73.6))
]

print(f'Cleaned rows: {len(df)}')


# ─── 3. Min / Max stats with NumPy
print('\n' + '=' * 60)
print('3. MIN / MAX STATISTICS (NumPy)')
print('=' * 60)

prices = df['PRICE'].to_numpy()
ppsf   = df['PRICE_PER_SQFT'].to_numpy()
sqft   = df['PROPERTYSQFT'].to_numpy()

stats = {
    'Price — min':       f'${np.min(prices):,.0f}',
    'Price — max':       f'${np.max(prices):,.0f}',
    'Price — mean':      f'${np.mean(prices):,.0f}',
    'Price — median':    f'${np.median(prices):,.0f}',
    'Price/sqft — min':  f'${np.min(ppsf):,.2f}',
    'Price/sqft — max':  f'${np.max(ppsf):,.2f}',
    'Price/sqft — mean': f'${np.mean(ppsf):,.2f}',
    'Price/sqft — std':  f'${np.std(ppsf):,.2f}',
    'Sqft — min':        f'{np.min(sqft):,.0f}',
    'Sqft — max':        f'{np.max(sqft):,.0f}',
}

for k, v in stats.items():
    print(f'  {k:<25} {v}')


# ─── 4. NumPy price-per-sqft bins
print('\n' + '=' * 60)
print('4. PRICE-PER-SQFT BINS (NumPy)')
print('=' * 60)

bin_edges   = np.histogram_bin_edges(ppsf, bins=5)
bin_indices = np.digitize(ppsf, bin_edges[1:-1])
df['BIN']   = bin_indices

for i in range(5):
    lo    = bin_edges[i]
    hi    = bin_edges[i + 1]
    count = np.sum(bin_indices == i)
    print(f'  Bin {i}: ${lo:>9.2f} – ${hi:>9.2f}   ({count} listings)')


# ─── 5. Charts
print('\n' + '=' * 60)
print('5. GENERATING CHARTS')
print('=' * 60)

BG = '#1a1a1a'
GRID = '#333333'
SPINE = '#444444'

def dark_axes(ax):
    ax.set_facecolor(BG)
    ax.tick_params(colors='white')
    ax.xaxis.label.set_color('white')
    ax.yaxis.label.set_color('white')
    ax.title.set_color('white')
    for spine in ax.spines.values():
        spine.set_edgecolor(SPINE)
    ax.grid(color=GRID, linewidth=0.5)


# 5a — Longitude vs Price per Sqft
fig, ax = plt.subplots(figsize=(8, 4), facecolor=BG)
ax.scatter(df['LONGITUDE'], df['PRICE_PER_SQFT'],
           s=6, alpha=0.6, color='cyan', linewidths=0)
ax.set_xlabel('Longitude')
ax.set_ylabel('Price per Sqft')
ax.set_title('Longitude vs. Price per Sqft')
dark_axes(ax)
plt.tight_layout()
plt.savefig('chart_longitude_vs_ppsf.png', dpi=150, facecolor=BG)
plt.show()
print('  Saved: chart_longitude_vs_ppsf.png')


# 5b — Latitude vs Price per Sqft
fig, ax = plt.subplots(figsize=(8, 4), facecolor=BG)
ax.scatter(df['LATITUDE'], df['PRICE_PER_SQFT'],
           s=6, alpha=0.6, color='yellow', linewidths=0)
ax.set_xlabel('Latitude')
ax.set_ylabel('Price per Sqft')
ax.set_title('Latitude vs. Price per Sqft')
dark_axes(ax)
plt.tight_layout()
plt.savefig('chart_latitude_vs_ppsf.png', dpi=150, facecolor=BG)
plt.show()
print('  Saved: chart_latitude_vs_ppsf.png')


# 5c — Lat/Lon scatter coloured by bin
bin_colors = ['#9b8fdf', '#f0997b', '#5dcaa5', '#fac775', '#e24b4a']
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG)
for b in range(5):
    sub = df[df['BIN'] == b]
    ax.scatter(sub['LONGITUDE'], sub['LATITUDE'],
               s=5, alpha=0.6, color=bin_colors[b],
               linewidths=0, label=f'Bin {b}')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
ax.set_title('Latitude / Longitude — coloured by price bin')
dark_axes(ax)
legend = ax.legend(facecolor='#2a2a2a', labelcolor='white', markerscale=2)
plt.tight_layout()
plt.savefig('chart_geo_scatter.png', dpi=150, facecolor=BG)
plt.show()
print('  Saved: chart_geo_scatter.png')


# 5d — Price/sqft histogram
fig, ax = plt.subplots(figsize=(8, 4), facecolor=BG)
clipped = ppsf[ppsf < np.percentile(ppsf, 99)]
ax.hist(clipped, bins=60, color='#5dcaa5', edgecolor='none', alpha=0.85)
ax.set_xlabel('Price per Sqft ($)')
ax.set_ylabel('Count')
ax.set_title('Price per Sqft distribution (99th percentile clipped)')
dark_axes(ax)
ax.grid(color=GRID, linewidth=0.5, axis='y')
plt.tight_layout()
plt.savefig('chart_ppsf_histogram.png', dpi=150, facecolor=BG)
plt.show()
print('  Saved: chart_ppsf_histogram.png')


# ─── 6. Interactive map — cheapest apartments
print('\n' + '=' * 60)
print('6. INTERACTIVE MAP (folium)')
print('=' * 60)

cheapest = df.nsmallest(200, 'PRICE_PER_SQFT').copy()

m = folium.Map(
    location=[cheapest['LATITUDE'].mean(), cheapest['LONGITUDE'].mean()],
    zoom_start=11,
    tiles='CartoDB dark_matter'
)

for _, row in cheapest.iterrows():
    address = row.get('ADDRESS', row.get('FORMATTED_ADDRESS', 'N/A'))
    popup_text = (
        f"<b>{address}</b><br>"
        f"Price: ${row['PRICE']:,.0f}<br>"
        f"Sqft: {row['PROPERTYSQFT']:,.0f}<br>"
        f"Price/sqft: ${row['PRICE_PER_SQFT']:,.2f}<br>"
        f"Type: {row.get('TYPE', 'N/A')}"
    )
    folium.CircleMarker(
        location=[row['LATITUDE'], row['LONGITUDE']],
        radius=6,
        color='orange',
        fill=True,
        fill_color='orange',
        fill_opacity=0.8,
        popup=folium.Popup(popup_text, max_width=220)
    ).add_to(m)

m.save('cheapest_apartments_map.html')
print('  Saved: cheapest_apartments_map.html')


print('\n' + '=' * 60)
print('7. SUMMARY TABLE BY BIN')
print('=' * 60)

summary = df.groupby('BIN')['PRICE_PER_SQFT'].agg(
    count='count',
    min='min',
    max='max',
    mean='mean',
    median='median'
).round(2)
summary.index.name = 'Price bin'
print(summary.to_string())

print('\nDone.')