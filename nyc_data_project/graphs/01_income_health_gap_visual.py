import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

# load exported csv file 
df = pd.read_csv("income_health_gap_202607121550.csv")

# flag the 10 "income outpaces health " neighborhoods 
flagged_pumas = df.nsmallest(10, 'rank_gap')['puma'].tolist()
df['flag'] = df['puma'].apply(lambda x: 'Income Outpaces Health' if x in flagged_pumas else 'Typical Pattern')

borough_colors = {
    'Manhattan': '#1f77b4',
    'Brooklyn': '#ff7f0e',
    'Queens': '#2ca02c',
    'Bronx': '#d62728',
    'Staten Island': '#9467bd'
}

# build the scatter plot
fig, ax = plt.subplots(figsize=(11, 7))

# trend line 
z = np.polyfit(df['median_income'], df['index_score'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['median_income'].min(), df['median_income'].max(), 100)
ax.plot(x_line, p(x_line), color='gray', linestyle='--', linewidth=1.2, alpha=0.6, label= 'Expected Trend', zorder=1)

# typical neighborhoods
typical = df[df['flag'] == 'Typical Pattern']
for borough, color in borough_colors.items():
    sub = typical[typical['borough'] == borough]
    ax.scatter(sub['median_income'], sub['index_score'], color = color, alpha=0.55, s=70, edgecolors='white', linewidths=0.6, zorder=2, label=borough)

# flagged neigborhoods
flagged = df[df['flag'] == 'Income Outpaces Health']
for borough, color in borough_colors.items():
    sub= flagged[flagged['borough'] == borough]
    ax.scatter(sub['median_income'], sub['index_score'], color = color, alpha= 0.95, s=170, edgecolors='black', linewidths=1.2, zorder=3)

# label the flagged neighborhoods
for _, row in flagged.iterrows():
    label = row['neighborhood_name'].split(',')[0].split('&')[0].strip()
    ax.annotate(label, (row['median_income'], row['index_score']), textcoords= 'offset points', xytext=(7,5), fontsize= 8, color='black', fontweight='bold')

ax.set_xlabel('Median Household Income ($)', fontsize= 12)
ax.set_ylabel('Financial Health Index Score', fontsize= 12)
ax.set_title("Income vs. Financial Health: Where Money Doesn't Predict Outcomes" , fontsize= 14, fontweight='bold', pad=15)

ax.text(0.5, 1.02, 
        '10 neighborhoods (bold outline) rank high on income but low on financial health', transform=ax.transAxes, ha='center', fontsize=9.5, style='italic', color='dimgray')


ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${int(x):,}'))
ax.legend(loc='upper left', fontsize=9 , framealpha= 0.9)
ax.grid(True, alpha=0.2)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.show()
