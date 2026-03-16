import pandas as pd

df = pd.read_excel('google_vs_facebook_ads.xlsx', sheet_name='Raw Data')
print("Data loaded!")

print("--- DUPLICATES ---")
duplicates = df[df.duplicated('Campaign_ID')]
print(f"Duplicate rows: {len(duplicates)}")
df = df.drop_duplicates('Campaign_ID')
print(f"Rows after removing duplicates: {len(df)}")

print()
print("--- NEGATIVE VALUES ---")
print(f"Negative budgets: {len(df[df['Budget ($)'] < 0])}")
print(f"Negative revenue: {len(df[df['Revenue ($)'] < 0])}")
print(f"Negative customers: {len(df[df['Customers_Acquired'] < 0])}")

print()
print("--- CTR AND CONVERSION RATE CHECK ---")
print(f"Bad CTR values: {len(df[(df['CTR'] < 0) | (df['CTR'] > 1)])}")
print(f"Bad Conversion Rate values: {len(df[(df['Conversion_Rate'] < 0) | (df['Conversion_Rate'] > 1)])}")

print()
print("--- PROFIT VERIFICATION ---")
df['Profit_Check'] = df['Revenue ($)'] - df['Ad_Spend ($)']
df['Profit_Match'] = abs(df['Profit ($)'] - df['Profit_Check']) < 0.01
print(f"Profit mismatches: {len(df[df['Profit_Match'] == False])}")

print()
print("--- ROI VERIFICATION ---")
df['ROI_Check'] = (df['Profit ($)'] / df['Ad_Spend ($)']) * 100
df['ROI_Match'] = abs(df['ROI (%)'] - df['ROI_Check']) < 0.01
print(f"ROI mismatches: {len(df[df['ROI_Match'] == False])}")

print()
print("--- WASTED CAMPAIGNS ---")
wasted = df[(df['Customers_Acquired'] == 0) & (df['Budget ($)'] > 0)]
print(f"Campaigns with budget but zero customers: {len(wasted)}")

print()
df_clean = df.drop(columns=['Profit_Check', 'Profit_Match', 'ROI_Check', 'ROI_Match'])
df_clean.to_excel('google_vs_facebook_ads_CLEAN.xlsx', index=False)
print("Clean dataset saved as google_vs_facebook_ads_CLEAN.xlsx")