import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("3_borough_comparison.csv")

df= df.sort_values('avg_median_income', ascending= False).reset_index(drop=True)

fig, ax1 = plt.subplots(figsize=(10, 6))
x= range(len(df))
bars= ax1.bar(x, df['avg_median_income'], color='#457B9D', alpha=0.85, width=0.55, label='Avg. Median Income', edgecolor='white')

ax1.set_xticks(x)
ax1.set_xticklabels(df['borough'], fontsize= 10.5)
ax1.set_ylabel('Average Median Household Income ($)', fontsize = 11, color='#457B9D')
ax1.tick_params(axis='y', labelcolor='#457B9D')
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'${int(v):,}'))
ax1.set_ylim(0, df['avg_median_income'].max() * 1.15)


for bar, value in zip(bars, df['avg_median_income']):
    ax1.annotate(f'${int(value):,}',
                 xy=(bar.get_x() + bar.get_width()/2, bar.get_height()),
                 xytext=(0, 10), textcoords='offset points',
                 ha='center', fontsize=9, color='#2d5573', fontweight='bold')
 
# Second axis: financial health index score as a line
ax2 = ax1.twinx()
ax2.plot(x, df['avg_index_score'], color='#E63946', marker='o', markersize=9,
          linewidth=2.5, label='Avg. Financial Health Index Score', zorder=5)
 
for xi, value in zip(x, df['avg_index_score']):
    ax2.annotate(f'{value:.2f}',
                 xy=(xi, value),
                 xytext=(0, -22), textcoords='offset points',
                 ha='center', fontsize=9.5, color='#b3212c', fontweight='bold')
 
ax2.set_ylabel('Average Financial Health Index Score', fontsize=11, color='#E63946')
ax2.tick_params(axis='y', labelcolor='#E63946')
ax2.set_ylim(0, df['avg_index_score'].max() * 1.5)

# styling and format 
ax1.set_title('Borough Comparison: Income vs. Financial Health',
               fontsize=14, fontweight='bold', pad=28)
ax1.text(0.5, 1.06, 'Financial health closely tracks income at the borough level',
         transform=ax1.transAxes, ha='center', fontsize=9.5, style='italic', color='dimgray')
 
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', fontsize=9.5, framealpha=0.9)
 
ax1.spines['top'].set_visible(False)
ax2.spines['top'].set_visible(False)
ax1.grid(axis='y', alpha=0.15)
 
plt.tight_layout()
plt.show()
