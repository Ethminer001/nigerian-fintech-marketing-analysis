import pandas as pd

df = pd.read_excel('google_vs_facebook_ads.xlsx', sheet_name='Raw Data')
print("Data loaded successfully!")

print("--- SHAPE ---")
print(df.shape)

print("--- COLUMNS ---")
print(df.columns.tolist())

print("--- FIRST 5 ROWS ---")
print(df.head())

print("--- DATA TYPES ---")
print(df.info())

print("--- STATISTICS ---")
print(df.describe())

print("--- CAMPAIGNS PER PLATFORM ---")
print(df['Platform'].value_counts())

print("--- INDUSTRIES ---")
print(df['Industry'].value_counts())

print("--- MONTHS ---")
print(df['Month'].value_counts().sort_index())

print("--- MISSING VALUES ---")
print(df.isnull().sum())