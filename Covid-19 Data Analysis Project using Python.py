# 🚀 Covid-19 Country-wise Data Analysis Project
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 📥 Load Dataset
df = pd.read_csv('Country_wise_latest.csv')

# 🧼 Data Cleaning
df.columns = df.columns.str.strip()  # Remove extra spaces
df.dropna(subset=['Confirmed', 'Deaths', 'Recovered'], inplace=True)  # Ensure key metrics are present

# 🧠 Feature Engineering
df['Death Rate (%)'] = (df['Deaths'] / df['Confirmed']) * 100
df['Recovery Rate (%)'] = (df['Recovered'] / df['Confirmed']) * 100
df['Active'] = df['Confirmed'] - df['Deaths'] - df['Recovered']

# 🔍 Overview
print("Dataset shape:", df.shape)
print("Top 5 countries by confirmed cases:")
print(df.sort_values(by='Confirmed', ascending=False).head())

# 📊 Visualization 1: Top 10 Countries by Confirmed Cases
top_confirmed = df.sort_values(by='Confirmed', ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(x='Confirmed', y='Country/Region', data=top_confirmed, palette='Reds_r')
plt.title('Top 10 Countries by Confirmed Covid-19 Cases')
plt.xlabel('Confirmed Cases')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

# 📉 Visualization 2: Top 10 Countries by Death Rate
high_death_rate = df[df['Confirmed'] > 10000].sort_values(by='Death Rate (%)', ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(x='Death Rate (%)', y='Country/Region', data=high_death_rate, palette='Blues_r')
plt.title('Top 10 Countries by Death Rate (Confirmed > 10,000)')
plt.xlabel('Death Rate (%)')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

# 📈 Visualization 3: Top 10 Countries by Recovery Rate
high_recovery = df[df['Confirmed'] > 10000].sort_values(by='Recovery Rate (%)', ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(x='Recovery Rate (%)', y='Country/Region', data=high_recovery, palette='Greens_r')
plt.title('Top 10 Countries by Recovery Rate (Confirmed > 10,000)')
plt.xlabel('Recovery Rate (%)')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

# 🔗 Visualization 4: Correlation Matrix
plt.figure(figsize=(8,6))
sns.heatmap(df[['Confirmed', 'Deaths', 'Recovered', 'Active']].corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Between Covid-19 Metrics')
plt.tight_layout()
plt.show()

# 📤 Optional: Export Cleaned Data
df.to_csv('cleaned_countrywise_covid.csv', index=False)
print("✅ Cleaned data exported as 'cleaned_countrywise_covid.csv'")