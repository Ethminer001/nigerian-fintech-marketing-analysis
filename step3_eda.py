import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load clean dataset
df = pd.read_excel('google_vs_facebook_ads_CLEAN.xlsx')
print("Data loaded!")

# Set style
sns.set_style("whitegrid")
colors = {"Google": "#4285F4", "Facebook": "#FF0000"}
# ---- CHART 1: Total Profit by Platform ----
plt.figure(figsize=(8, 5))
profit_by_platform = df.groupby('Platform')['Profit ($)'].sum().reset_index()
sns.barplot(data=profit_by_platform, x='Platform', y='Profit ($)', palette=colors)
plt.title('Total Profit by Platform', fontsize=14, fontweight='bold')
plt.ylabel('Total Profit ($)')
plt.xlabel('Platform')
plt.tight_layout()
plt.savefig('chart1_total_profit.png')
plt.close()
print("Chart 1 saved!")

# ---- CHART 2: Average ROI by Platform ----
plt.figure(figsize=(8, 5))
roi_by_platform = df.groupby('Platform')['ROI (%)'].mean().reset_index()
sns.barplot(data=roi_by_platform, x='Platform', y='ROI (%)', palette=colors)
plt.title('Average ROI by Platform', fontsize=14, fontweight='bold')
plt.ylabel('Average ROI (%)')
plt.xlabel('Platform')
plt.tight_layout()
plt.savefig('chart2_avg_roi.png')
plt.close()
print("Chart 2 saved!")

# ---- CHART 3: Average CPA by Platform ----
plt.figure(figsize=(8, 5))
cpa_by_platform = df.groupby('Platform')['CPA ($)'].mean().reset_index()
sns.barplot(data=cpa_by_platform, x='Platform', y='CPA ($)', palette=colors)
plt.title('Average CPA by Platform (Lower is Better)', fontsize=14, fontweight='bold')
plt.ylabel('Average CPA ($)')
plt.xlabel('Platform')
plt.tight_layout()
plt.savefig('chart3_avg_cpa.png')
plt.close()
print("Chart 3 saved!")

# ---- CHART 4: Total Customers Acquired by Platform ----
plt.figure(figsize=(8, 5))
customers_by_platform = df.groupby('Platform')['Customers_Acquired'].sum().reset_index()
sns.barplot(data=customers_by_platform, x='Platform', y='Customers_Acquired', palette=colors)
plt.title('Total Customers Acquired by Platform', fontsize=14, fontweight='bold')
plt.ylabel('Total Customers')
plt.xlabel('Platform')
plt.tight_layout()
plt.savefig('chart4_total_customers.png')
plt.close()
print("Chart 4 saved!")

# ---- CHART 5: Monthly Profit Trend ----
plt.figure(figsize=(12, 6))
month_order = ['Jan 2024','Feb 2024','Mar 2024','Apr 2024','May 2024','Jun 2024',
               'Jul 2024','Aug 2024','Sep 2024','Oct 2024','Nov 2024','Dec 2024']
monthly_profit = df.groupby(['Month', 'Platform'])['Profit ($)'].sum().reset_index()
monthly_profit['Month'] = pd.Categorical(monthly_profit['Month'], categories=month_order, ordered=True)
monthly_profit = monthly_profit.sort_values('Month')
sns.lineplot(data=monthly_profit, x='Month', y='Profit ($)', hue='Platform', palette=colors, marker='o')
plt.title('Monthly Profit Trend by Platform', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
plt.ylabel('Total Profit ($)')
plt.xlabel('Month')
plt.tight_layout()
plt.savefig('chart5_monthly_trend.png')
plt.close()
print("Chart 5 saved!")

# ---- CHART 6: Average ROI by Industry ----
plt.figure(figsize=(12, 6))
roi_industry = df.groupby(['Industry', 'Platform'])['ROI (%)'].mean().reset_index()
sns.barplot(data=roi_industry, x='Industry', y='ROI (%)', hue='Platform', palette=colors)
plt.title('Average ROI by Industry and Platform', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
plt.ylabel('Average ROI (%)')
plt.xlabel('Industry')
plt.tight_layout()
plt.savefig('chart6_roi_by_industry.png')
plt.close()
print("Chart 6 saved!")

# ---- CHART 7: Budget vs Profit Scatter ----
plt.figure(figsize=(10, 6))
for platform, group in df.groupby('Platform'):
    plt.scatter(group['Budget ($)'], group['Profit ($)'], 
                label=platform, alpha=0.5, color=colors[platform])
plt.title('Budget vs Profit by Platform', fontsize=14, fontweight='bold')
plt.xlabel('Budget ($)')
plt.ylabel('Profit ($)')
plt.legend()
plt.tight_layout()
plt.savefig('chart7_budget_vs_profit.png')
plt.close()
print("Chart 7 saved!")

# ---- CHART 8: ROI Distribution Box Plot ----
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Platform', y='ROI (%)', palette=colors)
plt.title('ROI Distribution by Platform', fontsize=14, fontweight='bold')
plt.ylabel('ROI (%)')
plt.xlabel('Platform')
plt.tight_layout()
plt.savefig('chart8_roi_distribution.png')
plt.close()
print("Chart 8 saved!")

# ---- CHART 9: Average ARPU by Platform ----
plt.figure(figsize=(8, 5))
arpu_by_platform = df.groupby('Platform')['ARPU ($)'].mean().reset_index()
sns.barplot(data=arpu_by_platform, x='Platform', y='ARPU ($)', palette=colors)
plt.title('Average Revenue Per User (ARPU) by Platform', fontsize=14, fontweight='bold')
plt.ylabel('Average ARPU ($)')
plt.xlabel('Platform')
plt.tight_layout()
plt.savefig('chart9_avg_arpu.png')
plt.close()
print("Chart 9 saved!")

# ---- CHART 10: Correlation Heatmap ----
plt.figure(figsize=(12, 8))
numeric_cols = df.select_dtypes(include='number')
sns.heatmap(numeric_cols.corr(), annot=True, fmt='.2f', cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap of All Numeric Columns', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('chart10_correlation_heatmap.png')
plt.close()
print("Chart 10 saved!")

print()
print("All 10 charts saved successfully!")
