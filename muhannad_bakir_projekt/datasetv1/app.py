import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# för att läsa in data från CSV 
df = pd.read_csv('datasetv1/steam_games_cleaned.csv')

#  Dataförädling
df['Release date'] = pd.to_datetime(df['Release date'], errors='coerce')
df['Total_Reviews'] = df['Positive'] + df['Negative']
df['Release Year'] = df['Release date'].dt.year
df['Release_Month'] = df['Release date'].dt.month
df['Playtime_per_Dollar'] = df['Average playtime forever'] / (df['Price'] + 1)

# Skapa Rating i procent för att kunna se Ratings vs CCU
df['Rating_Percentage'] = (df['Positive'] / df['Total_Reviews'] * 100).fillna(0)

#  STATISTIK OCH TABELLER 
print("\n--- Statistisk sammanfattning ---")
print(df[['Price', 'Positive', 'Peak CCU', 'Average playtime forever']].describe())

# GRAFER 

# Graf 1: Prisfördelning (Histogram)
plt.figure(figsize=(10, 5))
df[df['Price'] < 50]['Price'].hist(bins=20, color='skyblue', edgecolor='black')
plt.title('Graf 1: Fördelning av spelpriser (Under 50$)')
plt.xlabel('Pris ($)')
plt.ylabel('Antal spel')
plt.savefig('1_histogram_pris.png')

# Graf 2: Price vs. Positive Reviews
plt.figure(figsize=(12, 6))
price_bins = [0, 5, 10, 20, 30, 50, 70]
df['Price_Bracket'] = pd.cut(df['Price'], bins=price_bins)
sns.boxplot(data=df, x='Price_Bracket', y='Positive', palette='Set2', showfliers=False)
plt.title('Graf 2: Fördelning av Positiva Recensioner per Prisklass (Utan Outliers)')
plt.xlabel('Prisklass ($)')
plt.ylabel('Antal Positiva Recensioner')
plt.savefig('2_price_vs_positive_box.png')

# Graf 3: Ratings vs Concurrent Players
plt.figure(figsize=(12, 6))
rating_bins = range(0, 110, 10)
df['Rating_Group'] = pd.cut(df['Rating_Percentage'], bins=rating_bins)
sns.barplot(data=df, x='Rating_Group', y='Peak CCU', estimator='mean', errorbar=None, palette='viridis')
plt.title('Graf 3: Genomsnittliga Samtidiga Spelare (Peak CCU) per Betygsintervall')
plt.xlabel('Betyg (0-100%)')
plt.ylabel('Snitt Samtidiga Spelare')
plt.savefig('3_ratings_vs_ccu_bar.png')

# Graf 4: Heat Map 
plt.figure(figsize=(8, 6))
cols = ['Price', 'Positive', 'Negative', 'Peak CCU', 'Average playtime forever', 'Total_Reviews']
sns.heatmap(df[cols].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Graf 4: Heat Map - Samband mellan variabler')
plt.savefig('4_heatmap_korrelation.png')

# Graf 5: Säsongstrender Antal släpp per månad
plt.figure(figsize=(10, 6))
monthly = df.groupby('Release_Month', observed=True)['Name'].count()
monthly.plot(kind='bar', color='orange')
plt.title('Graf 5: Antal spelsläpp per månad')
plt.xlabel('Månad (1=Jan, 12=Dec)')
plt.ylabel('Antal spel')
plt.savefig('5_bar_monthly_releases.png')

print("\nKLART Graferna 1-5 har skapats och sparats.")
plt.show()