import pandas as pd

df = pd.read_excel('google_vs_facebook_ads_CLEAN.xlsx')

google = df[df['Platform'] == 'Google']
facebook = df[df['Platform'] == 'Facebook']

print("=" * 55)
print("   MONIEPOINT MARKETING CHANNEL ANALYSIS")
print("   Key Metric Calculations")
print("=" * 55)

# ---- METRIC 1: Average Cost Per Customer ----
google_cpa = google['CPA ($)'].mean()
facebook_cpa = facebook['CPA ($)'].mean()

print("\n📊 METRIC 1: Average Cost to Acquire 1 Customer")
print(f"   Google  : ${google_cpa:.2f}")
print(f"   Facebook: ${facebook_cpa:.2f}")
print(f"   Winner  : {'Google ✅' if google_cpa < facebook_cpa else 'Facebook ✅'}")
print(f"   Insight : Google is {facebook_cpa/google_cpa:.1f}x cheaper to acquire customers")

# ---- METRIC 2: Average Profit Per Customer ----
google_profit_per_cus = (google['Profit ($)'].sum() / google['Customers_Acquired'].sum())
facebook_profit_per_cus = (facebook['Profit ($)'].sum() / facebook['Customers_Acquired'].sum())

print("\n📊 METRIC 2: Average Profit Per Customer")
print(f"   Google  : ${google_profit_per_cus:.2f}")
print(f"   Facebook: ${facebook_profit_per_cus:.2f}")
print(f"   Winner  : {'Google ✅' if google_profit_per_cus > facebook_profit_per_cus else 'Facebook ✅'}")

# ---- METRIC 3: Average ROI ----
google_roi = google['ROI (%)'].mean()
facebook_roi = facebook['ROI (%)'].mean()

print("\n📊 METRIC 3: Average ROI")
print(f"   Google  : {google_roi:.2f}%")
print(f"   Facebook: {facebook_roi:.2f}%")
print(f"   Winner  : {'Google ✅' if google_roi > facebook_roi else 'Facebook ✅'}")
print(f"   Insight : Google ROI is {google_roi/facebook_roi:.1f}x higher than Facebook")

# ---- METRIC 4: Average Revenue Per User (ARPU) ----
google_arpu = google['ARPU ($)'].mean()
facebook_arpu = facebook['ARPU ($)'].mean()

print("\n📊 METRIC 4: Average Revenue Per User (ARPU)")
print(f"   Google  : ${google_arpu:.2f}")
print(f"   Facebook: ${facebook_arpu:.2f}")
print(f"   Winner  : {'Google ✅' if google_arpu > facebook_arpu else 'Facebook ✅'}")
print(f"   Insight : Facebook customers are worth ${facebook_arpu - google_arpu:.2f} more per user")

# ---- METRIC 5: Total Customers Acquired ----
google_customers = google['Customers_Acquired'].sum()
facebook_customers = facebook['Customers_Acquired'].sum()

print("\n📊 METRIC 5: Total Customers Acquired")
print(f"   Google  : {google_customers:,}")
print(f"   Facebook: {facebook_customers:,}")
print(f"   Winner  : {'Google ✅' if google_customers > facebook_customers else 'Facebook ✅'}")
print(f"   Insight : Google acquired {google_customers/facebook_customers:.1f}x more customers")

# ---- METRIC 6: Total Profit ----
google_profit = google['Profit ($)'].sum()
facebook_profit = facebook['Profit ($)'].sum()

print("\n📊 METRIC 6: Total Profit")
print(f"   Google  : ${google_profit:,.0f}")
print(f"   Facebook: ${facebook_profit:,.0f}")
print(f"   Winner  : {'Google ✅' if google_profit > facebook_profit else 'Facebook ✅'}")
print(f"   Insight : Google generated ${google_profit - facebook_profit:,.0f} more profit")

# ---- METRIC 7: Budget Efficiency ----
google_efficiency = google['Profit ($)'].sum() / google['Budget ($)'].sum()
facebook_efficiency = facebook['Profit ($)'].sum() / facebook['Budget ($)'].sum()

print("\n📊 METRIC 7: Budget Efficiency (Profit per $1 spent)")
print(f"   Google  : ${google_efficiency:.2f} profit per $1 spent")
print(f"   Facebook: ${facebook_efficiency:.2f} profit per $1 spent")
print(f"   Winner  : {'Google ✅' if google_efficiency > facebook_efficiency else 'Facebook ✅'}")

# ---- METRIC 8: With $10,000 Budget ----
print("\n📊 METRIC 8: If Moniepoint invests $10,000")
google_customers_10k = 10000 / google_cpa
facebook_customers_10k = 10000 / facebook_cpa
google_profit_10k = google_customers_10k * google_profit_per_cus
facebook_profit_10k = facebook_customers_10k * facebook_profit_per_cus

print(f"   Google  : {google_customers_10k:.0f} customers → ${google_profit_10k:,.0f} profit")
print(f"   Facebook: {facebook_customers_10k:.0f} customers → ${facebook_profit_10k:,.0f} profit")
print(f"   Winner  : {'Google ✅' if google_profit_10k > facebook_profit_10k else 'Facebook ✅'}")

# ---- FINAL SCORECARD ----
print("\n" + "=" * 55)
print("   FINAL SCORECARD")
print("=" * 55)

metrics = [
    ("Cost Per Customer (lower=better)", google_cpa, facebook_cpa, "lower"),
    ("Profit Per Customer", google_profit_per_cus, facebook_profit_per_cus, "higher"),
    ("Average ROI", google_roi, facebook_roi, "higher"),
    ("ARPU", google_arpu, facebook_arpu, "higher"),
    ("Total Customers", google_customers, facebook_customers, "higher"),
    ("Total Profit", google_profit, facebook_profit, "higher"),
    ("Budget Efficiency", google_efficiency, facebook_efficiency, "higher"),
    ("$10K Budget Profit", google_profit_10k, facebook_profit_10k, "higher"),
]

google_wins = 0
facebook_wins = 0

for metric, g_val, f_val, better in metrics:
    if better == "higher":
        winner = "Google ✅" if g_val > f_val else "Facebook ✅"
        if g_val > f_val:
            google_wins += 1
        else:
            facebook_wins += 1
    else:
        winner = "Google ✅" if g_val < f_val else "Facebook ✅"
        if g_val < f_val:
            google_wins += 1
        else:
            facebook_wins += 1
    print(f"   {metric:<35} → {winner}")

print(f"\n   Google Wins  : {google_wins}/8 metrics")
print(f"   Facebook Wins: {facebook_wins}/8 metrics")
print(f"\n   RECOMMENDED PLATFORM FOR MONIEPOINT: ", end="")
print("GOOGLE 🏆" if google_wins > facebook_wins else "FACEBOOK 🏆")
print("=" * 55)
