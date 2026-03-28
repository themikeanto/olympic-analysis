"""
120 Years of Modern Olympic Participation: An Analytical Review
================================================================
Author: Michael Antony
Course: QM 716 - Quantitative Methods, Boston University Questrom School of Business
Dataset: 271,116 athlete-event records from the modern Olympic Games (1896-2016)
Source: Maven Analytics (https://app.mavenanalytics.io/datasets)

This analysis examines participation trends, gender equity, country performance,
and the relationship between athlete characteristics and medal outcomes across
120 years of Olympic history.
"""

# ============================================================
# Setup & Data Loading
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from scipy import stats

# Plot styling
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['figure.dpi'] = 150
plt.rcParams['font.size'] = 11

# Load data
df = pd.read_csv('../data/athlete_events.csv')
countries = pd.read_csv('../data/country_definitions.csv', encoding='latin-1')

print(f"Dataset shape: {df.shape}")
print(f"Date range: {df['Year'].min()} - {df['Year'].max()}")
print(f"Unique athletes: {df['Name'].nunique():,}")
print(f"Unique events: {df['Event'].nunique()}")
print(f"Unique countries (NOC): {df['NOC'].nunique()}")
print(f"\nColumn types:\n{df.dtypes}")
print(f"\nMissing values:\n{df.isnull().sum()}")

# Merge country names
df = df.merge(countries[['NOC', 'region']], on='NOC', how='left')

# Split by season
summer = df[df['Season'] == 'Summer'].copy()
winter = df[df['Season'] == 'Winter'].copy()

print(f"\nSummer records: {len(summer):,}")
print(f"Winter records: {len(winter):,}")

# ============================================================
# Analysis 1: Growth of Events Over Time (Summer Olympics)
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 1: Growth of Olympic Events Over Time")
print("="*60)

# Count unique events per year by sex
summer_events = summer.groupby(['Year', 'Sex'])['Event'].nunique().reset_index()
summer_events.columns = ['Year', 'Sex', 'Event_Count']

male_events = summer_events[summer_events['Sex'] == 'M']
female_events = summer_events[summer_events['Sex'] == 'F']

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(male_events['Year'], male_events['Event_Count'], 'o-', color='#4A90D9',
        label='Male events', markersize=4, linewidth=1.5)
ax.plot(female_events['Year'], female_events['Event_Count'], 's-', color='#E85D75',
        label='Female events', markersize=4, linewidth=1.5)
ax.set_xlabel('Year')
ax.set_ylabel('Total Events')
ax.set_title('Total Number of Events in the Summer Olympics (1896-2016)', fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../visuals/01_events_growth_summer.png', bbox_inches='tight')
plt.show()

# Key insight
latest = summer_events[summer_events['Year'] == 2016]
print(f"\n2016 Rio Olympics:")
print(f"  Male events: {latest[latest['Sex']=='M']['Event_Count'].values[0]}")
print(f"  Female events: {latest[latest['Sex']=='F']['Event_Count'].values[0]}")

# ============================================================
# Analysis 2: Male vs Female Participation Trends
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 2: Gender Participation Trends")
print("="*60)

# Count unique athletes per year by sex
summer_participation = summer.groupby(['Year', 'Sex'])['Name'].nunique().reset_index()
summer_participation.columns = ['Year', 'Sex', 'Athlete_Count']

male_part = summer_participation[summer_participation['Sex'] == 'M']
female_part = summer_participation[summer_participation['Sex'] == 'F']

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(male_part['Year'], male_part['Athlete_Count'], 'o-', color='#4A90D9',
        label='Male athletes', markersize=4, linewidth=1.5)
ax.plot(female_part['Year'], female_part['Athlete_Count'], 's-', color='#E85D75',
        label='Female athletes', markersize=4, linewidth=1.5)

# Annotate the dips caused by historical events
ax.annotate('Great Depression\n(1932)', xy=(1932, 1281), xytext=(1938, 2000),
            arrowprops=dict(arrowstyle='->', color='gray'), fontsize=9, color='gray')
ax.annotate('Hungary/Suez\nBoycott (1956)', xy=(1956, 2813), xytext=(1945, 3500),
            arrowprops=dict(arrowstyle='->', color='gray'), fontsize=9, color='gray')
ax.annotate('Moscow Boycott\n(1980)', xy=(1980, 4093), xytext=(1970, 5500),
            arrowprops=dict(arrowstyle='->', color='gray'), fontsize=9, color='gray')

ax.set_xlabel('Year')
ax.set_ylabel('Number of Athletes')
ax.set_title("Men's and Women's Participation in the Summer Olympics (1896-2016)", fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../visuals/02_gender_participation_summer.png', bbox_inches='tight')
plt.show()

# Calculate gender ratio over time
gender_ratio = summer_participation.pivot(index='Year', columns='Sex', values='Athlete_Count').fillna(0)
gender_ratio['Female_Pct'] = gender_ratio['F'] / (gender_ratio['M'] + gender_ratio['F']) * 100
print(f"\nFemale participation percentage:")
print(f"  1900: {gender_ratio.loc[1900, 'Female_Pct']:.1f}%")
print(f"  1960: {gender_ratio.loc[1960, 'Female_Pct']:.1f}%")
print(f"  2000: {gender_ratio.loc[2000, 'Female_Pct']:.1f}%")
print(f"  2016: {gender_ratio.loc[2016, 'Female_Pct']:.1f}%")

# ============================================================
# Analysis 3: Top Participating Countries
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 3: Highest Participating Countries")
print("="*60)

# Summer: top 10 countries by unique athlete count
summer_countries = summer.groupby('region')['Name'].nunique().sort_values(ascending=False).head(10)
winter_countries = winter.groupby('region')['Name'].nunique().sort_values(ascending=False).head(10)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

axes[0].barh(summer_countries.index[::-1], summer_countries.values[::-1], color='#4A90D9', edgecolor='white')
axes[0].set_xlabel('Total Number of Athletes')
axes[0].set_title('Highest Participating Countries (Summer)', fontweight='bold')
for i, v in enumerate(summer_countries.values[::-1]):
    axes[0].text(v + 50, i, f'{v:,}', va='center', fontsize=9)

axes[1].barh(winter_countries.index[::-1], winter_countries.values[::-1], color='#5DCAA5', edgecolor='white')
axes[1].set_xlabel('Total Number of Athletes')
axes[1].set_title('Highest Participating Countries (Winter)', fontweight='bold')
for i, v in enumerate(winter_countries.values[::-1]):
    axes[1].text(v + 20, i, f'{v:,}', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('../visuals/03_top_countries_participation.png', bbox_inches='tight')
plt.show()

print("\nTop 10 Summer Olympics Countries (by unique athletes):")
for i, (country, count) in enumerate(summer_countries.items(), 1):
    print(f"  {i}. {country}: {count:,}")

print("\nTop 10 Winter Olympics Countries (by unique athletes):")
for i, (country, count) in enumerate(winter_countries.items(), 1):
    print(f"  {i}. {country}: {count:,}")

# ============================================================
# Analysis 4: Medal Count by Country and Season
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 4: Top 10 Countries by Medal Count")
print("="*60)

medals = df[df['Medal'].notna()].copy()

# Top 10 overall medal-winning countries
top_medal_countries = medals.groupby('region')['Medal'].count().sort_values(ascending=False).head(10).index

# Split by season for these countries
summer_medals = medals[medals['Season'] == 'Summer'].groupby('region')['Medal'].count()
winter_medals = medals[medals['Season'] == 'Winter'].groupby('region')['Medal'].count()

medal_comparison = pd.DataFrame({
    'Summer': summer_medals,
    'Winter': winter_medals
}).fillna(0).loc[top_medal_countries]

fig, ax = plt.subplots(figsize=(12, 6))
x = np.arange(len(top_medal_countries))
width = 0.35
bars1 = ax.bar(x - width/2, medal_comparison['Summer'], width, label='Summer', color='#4A90D9')
bars2 = ax.bar(x + width/2, medal_comparison['Winter'], width, label='Winter', color='#5DCAA5')
ax.set_xlabel('Country')
ax.set_ylabel('Number of Medals')
ax.set_title('Top 10 Countries With the Most Medals by Season', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(top_medal_countries, rotation=45, ha='right')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('../visuals/04_medals_by_country_season.png', bbox_inches='tight')
plt.show()

print("\nMedal counts (Summer | Winter | Total):")
for country in top_medal_countries:
    s = int(medal_comparison.loc[country, 'Summer'])
    w = int(medal_comparison.loc[country, 'Winter'])
    print(f"  {country}: {s:,} | {w:,} | {s+w:,}")

# ============================================================
# Analysis 5: Events Participated vs Medals Won (Regression)
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 5: Participation vs Medal Performance (Regression)")
print("="*60)

# Create medal indicator on each subset
summer['Medal_Won'] = summer['Medal'].notna().astype(int)
winter['Medal_Won'] = winter['Medal'].notna().astype(int)

# Aggregate by athlete for each season
def athlete_summary(data, season_name):
    athlete_agg = data.groupby('Name').agg(
        Total_Events=('Event', 'count'),
        Total_Medals=('Medal_Won', 'sum')
    ).reset_index()
    return athlete_agg

summer_athletes = athlete_summary(summer, 'Summer')
winter_athletes = athlete_summary(winter, 'Winter')

# Regression: Summer
slope_s, intercept_s, r_s, p_s, se_s = stats.linregress(
    summer_athletes['Total_Events'], summer_athletes['Total_Medals'])

# Regression: Winter
slope_w, intercept_w, r_w, p_w, se_w = stats.linregress(
    winter_athletes['Total_Events'], winter_athletes['Total_Medals'])

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Winter
axes[0].scatter(winter_athletes['Total_Events'], winter_athletes['Total_Medals'],
                alpha=0.3, s=10, color='#5DCAA5')
x_range_w = np.linspace(0, winter_athletes['Total_Events'].max(), 100)
axes[0].plot(x_range_w, intercept_w + slope_w * x_range_w, 'r-', linewidth=2,
             label=f'y = {intercept_w:.4f} + {slope_w:.4f}x')
axes[0].set_xlabel('Total Events Participated')
axes[0].set_ylabel('Total Medals Won')
axes[0].set_title('Winter Olympics', fontweight='bold')
axes[0].legend(fontsize=9)
axes[0].grid(True, alpha=0.3)

# Summer
axes[1].scatter(summer_athletes['Total_Events'], summer_athletes['Total_Medals'],
                alpha=0.3, s=10, color='#4A90D9')
x_range_s = np.linspace(0, summer_athletes['Total_Events'].max(), 100)
axes[1].plot(x_range_s, intercept_s + slope_s * x_range_s, 'r-', linewidth=2,
             label=f'y = {intercept_s:.4f} + {slope_s:.4f}x')
axes[1].set_xlabel('Total Events Participated')
axes[1].set_ylabel('Total Medals Won')
axes[1].set_title('Summer Olympics', fontweight='bold')
axes[1].legend(fontsize=9)
axes[1].grid(True, alpha=0.3)

plt.suptitle('Medals Won Based on Total Events Participated', fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('../visuals/05_events_vs_medals_regression.png', bbox_inches='tight')
plt.show()

print(f"\nWinter Olympics Regression:")
print(f"  Medals = {intercept_w:.4f} + {slope_w:.4f} x Total Events")
print(f"  R-squared: {r_w**2:.4f}")
print(f"  P-value: {p_w:.2e}")

print(f"\nSummer Olympics Regression:")
print(f"  Medals = {intercept_s:.4f} + {slope_s:.4f} x Total Events")
print(f"  R-squared: {r_s**2:.4f}")
print(f"  P-value: {p_s:.2e}")

# ============================================================
# Analysis 6: Greatest Olympians - Gold Medal Proportion
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 6: Greatest Olympians - Medal Breakdown")
print("="*60)

# Top 15 athletes by total medals
medal_athletes = df[df['Medal'].notna()].copy()
top_athletes = medal_athletes.groupby('Name').agg(
    Total_Medals=('Medal', 'count'),
    Gold=('Medal', lambda x: (x == 'Gold').sum()),
    Silver=('Medal', lambda x: (x == 'Silver').sum()),
    Bronze=('Medal', lambda x: (x == 'Bronze').sum()),
    Sport=('Sport', 'first')
).sort_values('Total_Medals', ascending=False).head(15)

# Shorten names for display
top_athletes.index = [name.split(' (')[0] if '(' in name else name for name in top_athletes.index]
short_names = []
for name in top_athletes.index:
    parts = name.split()
    if len(parts) > 2:
        short_names.append(f"{parts[0]} {parts[-1]}")
    else:
        short_names.append(name)

fig, ax = plt.subplots(figsize=(14, 7))
x = np.arange(len(top_athletes))
width = 0.6

ax.bar(x, top_athletes['Gold'], width, label='Gold', color='#FFD700', edgecolor='white')
ax.bar(x, top_athletes['Silver'], width, bottom=top_athletes['Gold'],
       label='Silver', color='#C0C0C0', edgecolor='white')
ax.bar(x, top_athletes['Bronze'], width,
       bottom=top_athletes['Gold'] + top_athletes['Silver'],
       label='Bronze', color='#CD7F32', edgecolor='white')

ax.set_xlabel('Athlete')
ax.set_ylabel('Number of Medals')
ax.set_title('Gold Medals as a Proportion of Total Medals Won by the Greatest Olympians', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels(short_names, rotation=45, ha='right', fontsize=9)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# Add total labels on top
for i, total in enumerate(top_athletes['Total_Medals']):
    ax.text(i, total + 0.3, str(total), ha='center', fontweight='bold', fontsize=9)

plt.tight_layout()
plt.savefig('../visuals/06_greatest_olympians.png', bbox_inches='tight')
plt.show()

print("\nTop 15 Olympians by Medal Count:")
for i, (name, row) in enumerate(top_athletes.iterrows(), 1):
    gold_pct = row['Gold'] / row['Total_Medals'] * 100
    print(f"  {i}. {name}: {int(row['Total_Medals'])} medals "
          f"({int(row['Gold'])}G/{int(row['Silver'])}S/{int(row['Bronze'])}B) "
          f"- {gold_pct:.0f}% gold [{row['Sport']}]")

# ============================================================
# Analysis 7: Michael Phelps - Height vs Swimming Performance
# ============================================================

print("\n" + "="*60)
print("ANALYSIS 7: Does Height Predict Swimming Success?")
print("="*60)

swimmers = df[(df['Sport'] == 'Swimming') & (df['Height'].notna())].copy()
swimmers['Medal_Won'] = swimmers['Medal'].notna().astype(int)

print(f"\nSwimmer sample size: {len(swimmers):,}")
print(f"Mean height: {swimmers['Height'].mean():.1f} cm")
print(f"Median height: {swimmers['Height'].median():.1f} cm")

# Regression: height vs medal
slope_h, intercept_h, r_h, p_h, se_h = stats.linregress(
    swimmers['Height'], swimmers['Medal_Won'])

fig, ax = plt.subplots(figsize=(12, 6))

# Bin heights and calculate win rate for cleaner visualization
height_bins = swimmers.groupby(pd.cut(swimmers['Height'], bins=20)).agg(
    Mean_Height=('Height', 'mean'),
    Medal_Rate=('Medal_Won', 'mean'),
    Count=('Medal_Won', 'count')
).dropna()

ax.scatter(height_bins['Mean_Height'], height_bins['Medal_Rate'],
           s=height_bins['Count']/5, alpha=0.6, color='#4A90D9', edgecolors='white')

x_range_h = np.linspace(swimmers['Height'].min(), swimmers['Height'].max(), 100)
ax.plot(x_range_h, intercept_h + slope_h * x_range_h, 'r-', linewidth=2,
        label=f'y = {intercept_h:.4f} + {slope_h:.5f}x')

# Mark Phelps
phelps_height = 193
phelps_predicted = intercept_h + slope_h * phelps_height
ax.axvline(x=phelps_height, color='#E85D75', linestyle='--', alpha=0.7)
ax.annotate(f'Michael Phelps\n(193 cm)', xy=(phelps_height, phelps_predicted),
            xytext=(phelps_height + 3, phelps_predicted + 0.05),
            arrowprops=dict(arrowstyle='->', color='#E85D75'),
            fontsize=10, color='#E85D75', fontweight='bold')

ax.set_xlabel('Height (cm)')
ax.set_ylabel('Medal Win Rate')
ax.set_title('Impact of Height on Swimming Medal Performance', fontweight='bold')
ax.legend(fontsize=9)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('../visuals/07_height_vs_swimming.png', bbox_inches='tight')
plt.show()

print(f"\nRegression: Winning Medal = {intercept_h:.4f} + {slope_h:.5f} x Height")
print(f"R-squared: {r_h**2:.4f} ({r_h**2*100:.2f}% of variance explained)")
print(f"P-value: {p_h:.2e}")
print(f"\nPhelps' height (193 cm) predicted value: {phelps_predicted:.3f}")
print(f"Phelps is taller than {(swimmers['Height'] < 193).mean()*100:.1f}% of Olympic swimmers")
print(f"\nConclusion: Height has a statistically significant (p < 0.001) but small")
print(f"effect on swimming medal success. R² = {r_h**2:.4f} means {r_h**2*100:.2f}% of")
print(f"variation is explained by height. The remaining {(1-r_h**2)*100:.2f}% comes from")
print(f"skill, training, technique, and other factors.")

# ============================================================
# Summary Statistics
# ============================================================

print("\n" + "="*60)
print("DATASET SUMMARY")
print("="*60)
print(f"Total records: {len(df):,}")
print(f"Unique athletes: {df['Name'].nunique():,}")
print(f"Countries represented: {df['NOC'].nunique()}")
print(f"Sports: {df['Sport'].nunique()}")
print(f"Events: {df['Event'].nunique()}")
print(f"Year range: {df['Year'].min()} - {df['Year'].max()}")
print(f"Total medals awarded: {df['Medal'].notna().sum():,}")
print(f"  Gold: {(df['Medal']=='Gold').sum():,}")
print(f"  Silver: {(df['Medal']=='Silver').sum():,}")
print(f"  Bronze: {(df['Medal']=='Bronze').sum():,}")

print("\n✓ All visualizations saved to ../visuals/")
print("✓ Analysis complete")
