import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('crop_cleaned.csv')

# Exclude coconut from crop/state rankings (nut-count vs tonnage, not comparable)
df_excl_coconut = df[df['Crop'] != 'Coconut']

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Crop Production Analysis — India (1997–2015)', fontsize=16, fontweight='bold')

# Chart 1: Production trend over time (national) — unaffected by coconut exclusion
yearly = df.groupby('Crop_Year')['Production'].sum()
axes[0, 0].plot(yearly.index, yearly.values, marker='o', color='#2C7A4B')
axes[0, 0].set_title('National Production Trend')
axes[0, 0].set_xlabel('Year')
axes[0, 0].set_ylabel('Total Production')
axes[0, 0].ticklabel_format(style='plain', axis='y')

# Chart 2: Top 10 states — EXCLUDING coconut
top_states = df_excl_coconut.groupby('State_Name')['Production'].sum().sort_values(ascending=False).head(10)
axes[0, 1].barh(top_states.index[::-1], top_states.values[::-1], color='#C6602C')
axes[0, 1].set_title('Top 10 States by Total Production (excl. Coconut)')
axes[0, 1].set_xlabel('Total Production')

# Chart 3: Top 10 crops — EXCLUDING coconut
top_crops = df_excl_coconut.groupby('Crop')['Production'].sum().sort_values(ascending=False).head(10)
axes[1, 0].bar(top_crops.index, top_crops.values, color='#4A6FA5')
axes[1, 0].set_title('Top 10 Crops by Total Production (excl. Coconut)')
axes[1, 0].tick_params(axis='x', rotation=45)

# Chart 4: Season-wise breakdown — legend instead of overlapping inline labels
season = df.groupby('Season')['Production'].sum().sort_values(ascending=False)
axes[1, 1].pie(season.values, autopct='%1.1f%%', colors=['#2C7A4B','#C6602C','#4A6FA5','#8B5FA3','#D4A24C'], pctdistance=0.75)
axes[1, 1].set_title('Production Share by Season')
axes[1, 1].legend(season.index, loc='center left', bbox_to_anchor=(1, 0.5), fontsize=8)

fig.text(0.5, 0.01, 'Note: Coconut excluded from crop/state charts — measured in nut-count, not tonnage, not comparable by weight to other crops.',
          ha='center', fontsize=9, style='italic', color='#555')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig('dashboard.png', dpi=150, bbox_inches='tight')
plt.show()

print("\n--- KEY NUMBERS FOR YOUR WRITEUP ---")
print(f"Top state (excl. coconut): {top_states.index[0]} ({top_states.values[0]:,.0f})")
print(f"Top crop (excl. coconut): {top_crops.index[0]} ({top_crops.values[0]:,.0f})")
print(f"Peak year: {yearly.idxmax()} ({yearly.max():,.0f})")
print(f"Dominant season: {season.index[0]} ({season.values[0]/season.sum()*100:.1f}%)")