import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


raw = pd.read_csv("5_demographic_pattern.csv").iloc[0]

demographics = ['White', 'Black', 'Asian', 'Hispanic', 'Other']
health_corr = [raw['corr_white'], raw['corr_black'], raw['corr_asian'],
               raw['corr_hispanic'], raw['corr_other']]
income_corr = [raw['corr_white_income'], raw['corr_black_income'], raw['corr_asian_income'],
               raw['corr_hispanic_income'], raw['corr_other_income']]

df = pd.DataFrame({'demographic': demographics, 'health_corr': health_corr, 'income_corr': income_corr})
df['gap'] = (df['health_corr'] - df['income_corr']).abs()
df = df.sort_values('income_corr').reset_index(drop=True)


fig, ax = plt.subplots(figsize=(9, 6))

y = np.arange(len(df))

# Connecting lines
for yi, row in zip(y, df.itertuples()):
    ax.plot([row.income_corr, row.health_corr], [yi, yi], color='#ccc', linewidth=2.5, zorder=1)

# Income dots
ax.scatter(df['income_corr'], y, s=180, color='#457B9D', zorder=3,
           label='Corr. with Median Income', edgecolors='white', linewidths=1.2)

# Health dots
ax.scatter(df['health_corr'], y, s=180, color='#E63946', zorder=3,
           label='Corr. with Financial Health', edgecolors='white', linewidths=1.2)

# Value labels
for yi, row in zip(y, df.itertuples()):
    ax.annotate(f'{row.income_corr:.2f}', xy=(row.income_corr, yi),
                xytext=(0, 14), textcoords='offset points', ha='center',
                fontsize=9, fontweight='bold', color='#2d5573')
    ax.annotate(f'{row.health_corr:.2f}', xy=(row.health_corr, yi),
                xytext=(0, -18), textcoords='offset points', ha='center',
                fontsize=9, fontweight='bold', color='#b3212c')

ax.axvline(0, color='black', linewidth=0.8, alpha=0.5)
ax.set_yticks(y)
ax.set_yticklabels([f'% {d}' for d in df['demographic']], fontsize=11)
ax.set_xlabel('Correlation Coefficient (r)', fontsize=11)
ax.set_title('Demographic Composition: Income vs. Financial Health Correlation',
             fontsize=13.5, fontweight='bold', pad=28)
ax.text(0.5, 1.06,
        'Every gray line shows a demographic correlating more strongly with health than income',
        transform=ax.transAxes, ha='center', fontsize=9.5, style='italic', color='dimgray')

ax.legend(loc='lower right', fontsize=9.5, framealpha=0.9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.grid(axis='x', alpha=0.2)
ax.set_xlim(-0.85, 0.95)

plt.tight_layout()
plt.show()