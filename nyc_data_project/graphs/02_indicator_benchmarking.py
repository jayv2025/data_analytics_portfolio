import pandas as pd 
import matplotlib.pyplot as plt

#load exported csv file
df= pd.read_csv("2_indicator_benchmarking.csv")

df = df.sort_values('avg_index_score', ascending = True).reset_index(drop=True)

# build the bar chart
fig, ax = plt.subplots(figsize= (10, 6))

# highlight weakest goal 
colors = ['#d62728' if i == 0 else '#1f77b4' for i in range(len(df))]

bars = ax.barh(df['goal_name'], df['avg_index_score'], color= colors, edgecolor='white', height=0.65)

# value labels at end of each bar
for bar, value in zip(bars, df['avg_index_score']):
    ax.text(bar.get_width() + 0.08, bar.get_y() + bar.get_height()/2, 
            f'{value:.2f}', va='center', fontsize= 10, fontweight='bold', color= 'black')
ax.set_xlabel('Average Financial Health Index Score', fontsize= 11)
ax.set_title("NYC's Weakest Financial Health Domain: Financial Services", fontsize=14, fontweight='bold', pad=28)
ax.text(0.5, 1.06,
        'Average index score by domain, across all 55 neighborhoods (lower = weaker)',
        transform=ax.transAxes, ha='center', fontsize=9.5, style='italic', color='dimgray')
# remove spines and ticks
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.grid(axis='x', alpha=0.2)
ax.set_xlim(0, df['avg_index_score'].max() * 1.15)

plt.tight_layout()
plt.show()

# finanical services indicator drivers 

df= pd.read_csv("/Users/jayvega/Documents/SQL_projects/nyc_data_project/graphs/2_financial_services_indicators.csv")

exclude = ['Bank / Credit Union Density', 'Bank / Credit Union-To-Nonbank Ratio']
pct_indicators = df[~df['indicator_name'].isin(exclude)].copy()
pct_indicators = pct_indicators.sort_values('avg_outcome', ascending=True).reset_index(drop=True)
 
# build the bar chart
fig, ax = plt.subplots(figsize=(10, 5.5))
 
colors = ['#E63946' if i == 0 else '#457B9D' for i in range(len(pct_indicators))]
 
bars = ax.barh(pct_indicators['indicator_name'], pct_indicators['avg_outcome'] * 100,
                color=colors, edgecolor='white', height=0.65)
 
for bar, value in zip(bars, pct_indicators['avg_outcome'] * 100):
    ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2,
            f'{value:.1f}%', va='center', fontsize=10, fontweight='bold', color='#333')
 
ax.set_xlabel('City-wide Average (%)', fontsize=11)
ax.set_title('Financial Services: Where Does NYC Fall Short?',
             fontsize=14, fontweight='bold', pad=28)
ax.text(0.5, 1.06,
        'Only 3.9% of bank branches accept IDNYC as identification',
        transform=ax.transAxes, ha='center', fontsize=9.5, style='italic', color='dimgray')
 
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.grid(axis='x', alpha=0.2)
ax.set_xlim(0, 100)
 
plt.tight_layout()
plt.show()