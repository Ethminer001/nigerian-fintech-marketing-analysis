\# Nigerian Fintech Marketing Channel Analysis

\## Google Ads vs Facebook Ads — Which Platform Should a Fintech Company Choose?



!\[Dashboard Overview](dashboard\_overview.png)



\---

## ⚠️ Disclaimer
> This is an **independent portfolio project** created for learning and demonstration purposes only.
> 
> - All data in this project is **100% synthetic** (artificially generated)
> - This project is **not affiliated with, endorsed by, or commissioned by** any company
> - No real company data, financials, or proprietary information was used
> - Any resemblance to real campaign performance is purely coincidental
> - This project was built to demonstrate data analysis skills using a Nigerian fintech context

---
```

\## Project Overview

This is an end-to-end Data Analyst portfolio project analyzing 500 synthetic ad campaigns 

across 10 Nigerian industries and 12 months (January to December 2024).



The goal is to answer one business question:

> \*\*Should a Nigerian fintech company invest their marketing budget in Google Ads or Facebook Ads?\*\*



> Note: This is an independent portfolio project using synthetic data generated for 

> learning purposes. It is not affiliated with any company.



\---



\## Tools Used

\- \*\*Python\*\* — Data exploration, cleaning, EDA, metrics calculation

\- \*\*Pandas\*\* — Data manipulation

\- \*\*Plotly\*\* — Interactive charts

\- \*\*MySQL\*\* — SQL analysis (23 queries)

\- \*\*Power BI\*\* — Interactive dashboard

\- \*\*Git\*\* — Version control



\---



\## Dataset

\- 500 campaigns across Google and Facebook

\- 10 Nigerian industries (Fintech, Banking, E-commerce, Healthcare etc.)

\- 12 months of data (Jan 2024 — Dec 2024)

\- 20 columns including Budget, CPM, CTR, Conversion Rate, CPA, ROI, ARPU, Profit



\---



\## Project Structure

```

nigerian-fintech-marketing-analysis/

│

├── google\_vs\_facebook\_ads.xlsx          # Original dataset

├── google\_vs\_facebook\_ads\_CLEAN.xlsx    # Cleaned dataset

│

├── step1\_explore.py                     # Data exploration

├── step2\_clean.py                       # Data cleaning

├── step3\_eda.py                         # EDA (matplotlib)

├── step3\_eda\_plotly.py                  # EDA (Plotly)

├── step4\_load\_mysql.py                  # Load data into MySQL

├── step4\_queries.sql                    # 23 SQL queries

├── step5\_metrics.py                     # Key metric calculations

├── step7\_recommendation.py             # Final recommendation

│

├── chart1\_total\_profit.png

├── chart2\_avg\_roi.png

├── chart3\_avg\_cpa.png

├── chart4\_total\_customers.png

├── chart5\_monthly\_trend.png

├── chart6\_roi\_by\_industry.png

├── chart7\_budget\_vs\_profit.png

├── chart8\_roi\_distribution.png

├── chart9\_avg\_arpu.png

├── chart10\_correlation\_heatmap.png

│

├── Moniepoint\_Marketing\_Analysis.pbix   # Power BI dashboard

├── dashboard\_overview.png              # Dashboard screenshot page 1

├── dashboard\_deepdive.png              # Dashboard screenshot page 2

├── dashboard\_recommendation.png       # Dashboard screenshot page 3

│

└── Final\_Recommendation.txt            # Final recommendation report

```



\---



\## Key Findings



| Metric | Google | Facebook | Winner |

|---|---|---|---|

| Total Profit | $635M | $276M | Google |

| Average ROI | 9,541% | 4,685% | Google |

| Cost Per Acquisition | $0.74 | $2.09 | Google |

| Total Customers | 12.4M | 4.1M | Google |

| Budget Efficiency | $97.81/$1 | $46.67/$1 | Google |

| Revenue Per User | $50.96 | $71.03 | Facebook |

| Profit Per Customer | $51.04 | $67.76 | Facebook |



\*\*Final Score: Google 6/8 | Facebook 2/8\*\*



\---



\## Dashboard Preview



\### Page 1 — Overview

!\[Overview](dashboard\_overview.png)



\### Page 2 — Deep Dive

!\[Deep Dive](dashboard\_deepdive.png)



\### Page 3 — Recommendation

!\[Recommendation](dashboard\_recommendation.png)



\---



\## SQL Analysis

23 queries written covering:

\- Basic aggregations and filtering

\- CASE WHEN logic

\- Subqueries

\- CTEs (Common Table Expressions)

\- Window functions: RANK(), ROW\_NUMBER(), LAG(), NTILE(), SUM() OVER



\---



\## Final Recommendation

> \*\*Google Ads is the recommended platform for fixed budgets.\*\*

> Google acquires customers 2.8x cheaper ($0.74 vs $2.09 CPA),

> delivers 2x higher ROI (9,541% vs 4,685%), and generates

> $358M more total profit.

>

> \*\*Facebook Ads is recommended for unlimited budgets\*\* due to

> its larger audience reach and higher value customers ($71 ARPU vs $51).



\---



\## Author

\*\*Olowu Abraham Aduragbemi (Erii)\*\*

IBM Certified Data Scientist \& Data Analyst

Lagos, Nigeria



\- Portfolio: \[ethminer001.github.io](https://ethminer001.github.io)

\- GitHub: \[github.com/Ethminer001](https://github.com/Ethminer001)

```



\---

