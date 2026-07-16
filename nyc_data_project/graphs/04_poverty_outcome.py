import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np

df = pd.read_csv("4_poverty_outcome.csv")

r= df['poverty_rate'].corr(df['index_score'])


borough_colors = {
    'Manhattan': '#1f77b4',
    'Brooklyn': '#ff7f0e',
    'Queens': '#2ca02c',
    'Bronx': '#d62728',
    'Staten Island': '#9467bd'
}

fig, ax = plt.subplots(figsize=(10, 7))

z = np.polyfit(df['poverty_rate'], df['index_score'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['poverty_rate'].min(), df['poverty_rate'].max(), 100)
ax.plot(x_line, p(x_line), color='gray', linestyle='--', linewidth=1.4, alpha=0.7, zorder=1)

for borough, color in borough_colors.items():
    sub = df[df['borough'] == borough]
    ax.scatter(sub['poverty_rate'], sub['index_score'], color=color, alpha= 0.75, s=90, edgecolors='white', linewidths=0.8, zorder=2, label=borough)

ax.annotate(f'r = {r:.2f}', xy=(0.05, 0.08), xycoords='axes fraction',
            fontsize=15, fontweight='bold', color='#333',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='#ccc'))

ax.set_xlabel('Poverty Rate', fontsize = 11)
ax.set_ylabel('Financial Health Index Score', fontsize = 11)
ax.set_title('Poverty Rate vs. Financial Health: A Strong Negative Relationship')
ax.text(0.5, 1.06, 'Higher poverty consistently predicts lower financial health citywide', transform= ax.transAxes, ha='center', fontsize=9.5, style='italic', color='dimgray')
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{v:.0%}' if v <= 1 else f'{v:.1f}'))
ax.legend(loc='upper right', fontsize = 9.5, framealpha = 0.9)
ax.grid(True, alpha = 0.2)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.show()
