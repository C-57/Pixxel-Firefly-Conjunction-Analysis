import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

pairs = {
    'F1_vs_C3': ('Firefly-1', 'Cartosat-3'),
    'F2_vs_C3': ('Firefly-2', 'Cartosat-3'),
    'F3_vs_C3': ('Firefly-3', 'Cartosat-3'),
    'F1_vs_F2': ('Firefly-1', 'Firefly-2'),
    'F1_vs_F3': ('Firefly-1', 'Firefly-3'),
    'F2_vs_F3': ('Firefly-2', 'Firefly-3'),
}

print("=" * 55)
print("   SSA CONJUNCTION ANALYSIS REPORT")
print("   Pixxel Firefly Constellation + ISRO Cartosat-3")
print("   Analysis Period: 20 Mar 2026 - 27 Mar 2026")
print("=" * 55)

results = []

for filename, (sat1, sat2) in pairs.items():
    df = pd.read_csv(f'{filename}.txt', sep=r'\s+',
                     skiprows=1, header=None, engine='python')
    df.columns = ['Day', 'Month', 'Year', 'Time', 'S1X', 'S1Y', 'S1Z', 'S2X', 'S2Y', 'S2Z']

    for col in ['S1X', 'S1Y', 'S1Z', 'S2X', 'S2Y', 'S2Z']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna()

    df['DateTime'] = pd.to_datetime(
        df['Day'].astype(str) + ' ' + df['Month'] + ' ' + df['Year'].astype(str) + ' ' + df['Time'],
        format='%d %b %Y %H:%M:%S.%f'
    )

    df['Distance_km'] = np.sqrt(
        (df['S1X'] - df['S2X'])**2 +
        (df['S1Y'] - df['S2Y'])**2 +
        (df['S1Z'] - df['S2Z'])**2
    )

    min_idx = df['Distance_km'].idxmin()
    min_row = df.loc[min_idx]
    min_dist = min_row['Distance_km']
    min_time = min_row['DateTime']

    results.append({
        'Pair': f'{sat1} vs {sat2}',
        'Closest Approach (km)': round(min_dist, 2),
        'Time of Closest Approach': min_time.strftime('%d %b %Y %H:%M UTC'),
        'Events < 100km': len(df[df['Distance_km'] < 100]),
        'Events < 10km': len(df[df['Distance_km'] < 10]),
    })

    # Plot
    plt.figure(figsize=(12, 4))
    plt.plot(df['DateTime'], df['Distance_km'], color='red', linewidth=0.8)
    plt.axhline(y=100, color='orange', linestyle='--', linewidth=1, label='100km threshold')
    plt.axhline(y=10, color='darkred', linestyle='--', linewidth=1, label='10km threshold')
    plt.title(f'{sat1} vs {sat2} — Separation Distance (7 days)')
    plt.xlabel('Date')
    plt.ylabel('Distance (km)')
    plt.legend()
    plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    plt.gca().xaxis.set_major_locator(mdates.DayLocator())
    plt.gcf().autofmt_xdate()
    plt.tight_layout()
    plt.savefig(f'{filename}.png', dpi=150)
    plt.close()
    print(f"  Plot saved: {filename}.png")

# Summary table
print("\n--- SUMMARY TABLE ---")
results_df = pd.DataFrame(results)
print(results_df.to_string(index=False))
print("\nAnalysis complete.")