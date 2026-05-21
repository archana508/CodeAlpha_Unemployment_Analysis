# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment in India.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Rename columns for easy use
df.columns = [
    "States",
    "Date",
    "Frequency",
    "Estimated Unemployment Rate",
    "Estimated Employed",
    "Estimated Labour Participation Rate",
    "Region"
]

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Unemployment rate by region
plt.figure(figsize=(10,6))
sns.barplot(
    x="Region",
    y="Estimated Unemployment Rate",
    data=df
)
plt.xticks(rotation=45)
plt.title("Unemployment Rate by Region")
plt.show()

# Covid impact analysis (2020 unemployment)
covid_data = df[df["Date"].dt.year == 2020]

plt.figure(figsize=(12,6))
sns.lineplot(
    x="Date",
    y="Estimated Unemployment Rate",
    hue="Region",
    data=covid_data
)

plt.title("Covid-19 Impact on Unemployment")
plt.xticks(rotation=45)
plt.show()

# Heatmap
numeric_df = df.select_dtypes(include=['float64', 'int64'])

plt.figure(figsize=(8,5))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("\nProject Completed Successfully")