import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# First 5 rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Remove missing values
df = df.dropna()

# Rename columns
df.columns = df.columns.str.strip()

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Plot unemployment trend
plt.figure(figsize=(12,6))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', data=df)

plt.title("Unemployment Rate in India")
plt.xticks(rotation=45)
plt.show()
covid_data = df[df['Date'] >= '2020-03-01']

plt.figure(figsize=(12,6))
sns.lineplot(
    x='Date',
    y='Estimated Unemployment Rate (%)',
    data=covid_data
)

plt.title("Covid-19 Impact on Unemployment")
plt.xticks(rotation=45)
plt.show()
state_avg = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

print(state_avg.sort_values(ascending=False))
plt.figure(figsize=(10,8))

pivot = df.pivot_table(
    values='Estimated Unemployment Rate (%)',
    index='Region',
    aggfunc='mean'
)

sns.heatmap(pivot, annot=True)

plt.title("State Wise Unemployment Heatmap")
plt.show()