recommendation = """
=============================================================
   NIGERIAN FINTECH MARKETING CHANNEL ANALYSIS
   Final Recommendation Report
   Prepared by: Olowu Abraham Aduragbemi
   IBM Certified Data Scientist & Data Analyst
   Date: March 2026
   Note: Independent portfolio project using synthetic data.
   Not affiliated with any company.
=============================================================

EXECUTIVE SUMMARY
-----------------
After analyzing 500 ad campaigns across 10 Nigerian industries
and 12 months (January to December 2024), Google Ads is the
recommended marketing channel for customer acquisition.

Google wins 6 out of 8 key performance metrics and generates
$358 million more profit than Facebook at equivalent spend.

KEY FINDINGS
------------
1. TOTAL PROFIT
   Google  : $635,021,741
   Facebook: $276,354,137
   Google generates 2.3x more total profit

2. AVERAGE ROI
   Google  : 9,541%
   Facebook: 4,685%
   For every $1 spent Google returns $95 vs Facebook $46

3. COST PER ACQUISITION
   Google  : $0.74 per customer
   Facebook: $2.09 per customer
   Google acquires customers 2.8x cheaper

4. TOTAL CUSTOMERS ACQUIRED
   Google  : 12,441,802
   Facebook: 4,078,282
   Google acquires 3x more customers

5. AVERAGE REVENUE PER USER
   Google  : $50.96
   Facebook: $71.03
   Facebook customers are worth $20 more individually

6. BUDGET EFFICIENCY
   Google  : $97.81 profit per $1 spent
   Facebook: $46.67 profit per $1 spent
   Google is 2x more efficient per dollar

7. $10,000 BUDGET SIMULATION
   Google  : 13,441 customers, $686,013 profit
   Facebook: 4,789 customers, $324,526 profit
   Google delivers 2x more profit at fixed budget

8. PROFIT PER CUSTOMER
   Google  : $51.04
   Facebook: $67.76
   Facebook wins on individual customer value

FINAL SCORE: Google 6/8 | Facebook 2/8

RECOMMENDATION
--------------
Invest 70% of marketing budget in Google Ads.
Invest 30% in Facebook Ads for brand awareness.

WHEN TO CHOOSE FACEBOOK
------------------------
1. Unlimited budget - Facebook has 3x more reach
2. Premium targeting - Facebook ARPU is $20 higher
3. Brand awareness - Facebook reaches more people

NEXT STEPS
----------
1. Run 30-day pilot with 70% budget on Google Ads
2. Track CPA and ROI against these benchmarks
3. A/B test 2 creatives per campaign
4. Review monthly and adjust allocation
5. Use Facebook for retargeting unconverted clicks

=============================================================
   Olowu Abraham Aduragbemi
   IBM Certified Data Scientist and Data Analyst
   Portfolio: ethminer001.github.io
   GitHub: github.com/Ethminer001
=============================================================
"""

print(recommendation)

with open('Final_Recommendation.txt', 'w', encoding='utf-8') as f:
    f.write(recommendation)

print("Report saved as Final_Recommendation.txt")

