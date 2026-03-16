import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_excel('google_vs_facebook_ads_CLEAN.xlsx')
print("Data loaded!")

colors = {"Google": "#4285F4", "Facebook": "#E1306C"}

month_order = ['Jan 2024','Feb 2024','Mar 2024','Apr 2024','May 2024','Jun 2024',
               'Jul 2024','Aug 2024','Sep 2024','Oct 2024','Nov 2024','Dec 2024']

# ---- CHART 1: Total Profit by Platform ----
profit = df.groupby('Platform')['Profit ($)'].sum().reset_index()
fig1 = px.bar(profit, x='Platform', y='Profit ($)',
              color='Platform', color_discrete_map=colors,
              title='Total Profit by Platform',
              text_auto='.2s')
fig1.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    showlegend=False,
    yaxis=dict(gridcolor='#ECECEC', title='Total Profit ($)'),
    xaxis=dict(title='Platform')
)
fig1.update_traces(marker_line_width=0, textposition='outside')
fig1.write_image('chart1_total_profit.png', width=800, height=500, scale=2)
print("Chart 1 saved!")

# ---- CHART 2: Average ROI by Platform ----
roi = df.groupby('Platform')['ROI (%)'].mean().reset_index()
fig2 = px.bar(roi, x='Platform', y='ROI (%)',
              color='Platform', color_discrete_map=colors,
              title='Average ROI by Platform',
              text_auto='.2s')
fig2.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    showlegend=False,
    yaxis=dict(gridcolor='#ECECEC', title='Average ROI (%)'),
    xaxis=dict(title='Platform')
)
fig2.update_traces(marker_line_width=0, textposition='outside')
fig2.write_image('chart2_avg_roi.png', width=800, height=500, scale=2)
print("Chart 2 saved!")

# ---- CHART 3: Average CPA by Platform ----
cpa = df.groupby('Platform')['CPA ($)'].mean().reset_index()
fig3 = px.bar(cpa, x='Platform', y='CPA ($)',
              color='Platform', color_discrete_map=colors,
              title='Average CPA by Platform (Lower is Better)',
              text_auto='.2f')
fig3.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    showlegend=False,
    yaxis=dict(gridcolor='#ECECEC', title='Average CPA ($)'),
    xaxis=dict(title='Platform')
)
fig3.update_traces(marker_line_width=0, textposition='outside')
fig3.write_image('chart3_avg_cpa.png', width=800, height=500, scale=2)
print("Chart 3 saved!")

# ---- CHART 4: Total Customers Acquired ----
customers = df.groupby('Platform')['Customers_Acquired'].sum().reset_index()
fig4 = px.bar(customers, x='Platform', y='Customers_Acquired',
              color='Platform', color_discrete_map=colors,
              title='Total Customers Acquired by Platform',
              text_auto='.2s')
fig4.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    showlegend=False,
    yaxis=dict(gridcolor='#ECECEC', title='Total Customers'),
    xaxis=dict(title='Platform')
)
fig4.update_traces(marker_line_width=0, textposition='outside')
fig4.write_image('chart4_total_customers.png', width=800, height=500, scale=2)
print("Chart 4 saved!")

# ---- CHART 5: Monthly Profit Trend ----
monthly = df.groupby(['Month', 'Platform'])['Profit ($)'].sum().reset_index()
monthly['Month'] = pd.Categorical(monthly['Month'], categories=month_order, ordered=True)
monthly = monthly.sort_values('Month')
fig5 = px.line(monthly, x='Month', y='Profit ($)', color='Platform',
               color_discrete_map=colors,
               title='Monthly Profit Trend by Platform',
               markers=True)
fig5.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    yaxis=dict(gridcolor='#ECECEC', title='Total Profit ($)'),
    xaxis=dict(title='Month', tickangle=45),
    legend=dict(title='Platform', bgcolor='#F8F9FA', bordercolor='#ECECEC', borderwidth=1)
)
fig5.update_traces(line=dict(width=3), marker=dict(size=8))
fig5.write_image('chart5_monthly_trend.png', width=1100, height=550, scale=2)
print("Chart 5 saved!")

# ---- CHART 6: ROI by Industry ----
roi_industry = df.groupby(['Industry', 'Platform'])['ROI (%)'].mean().reset_index()
fig6 = px.bar(roi_industry, x='Industry', y='ROI (%)', color='Platform',
              color_discrete_map=colors, barmode='group',
              title='Average ROI by Industry and Platform')
fig6.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    yaxis=dict(gridcolor='#ECECEC', title='Average ROI (%)'),
    xaxis=dict(title='Industry', tickangle=45),
    legend=dict(title='Platform', bgcolor='#F8F9FA', bordercolor='#ECECEC', borderwidth=1)
)
fig6.write_image('chart6_roi_by_industry.png', width=1100, height=550, scale=2)
print("Chart 6 saved!")

# ---- CHART 7: Budget vs Profit Scatter ----
fig7 = px.scatter(df, x='Budget ($)', y='Profit ($)', color='Platform',
                  color_discrete_map=colors,
                  title='Budget vs Profit by Platform',
                  opacity=0.6, trendline='ols')
fig7.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    yaxis=dict(gridcolor='#ECECEC', title='Profit ($)'),
    xaxis=dict(gridcolor='#ECECEC', title='Budget ($)'),
    legend=dict(title='Platform', bgcolor='#F8F9FA', bordercolor='#ECECEC', borderwidth=1)
)
fig7.write_image('chart7_budget_vs_profit.png', width=1000, height=550, scale=2)
print("Chart 7 saved!")

# ---- CHART 8: ROI Distribution Box Plot ----
fig8 = px.box(df, x='Platform', y='ROI (%)', color='Platform',
              color_discrete_map=colors,
              title='ROI Distribution by Platform',
              points='outliers')
fig8.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    showlegend=False,
    yaxis=dict(gridcolor='#ECECEC', title='ROI (%)'),
    xaxis=dict(title='Platform')
)
fig8.write_image('chart8_roi_distribution.png', width=800, height=500, scale=2)
print("Chart 8 saved!")

# ---- CHART 9: Average ARPU by Platform ----
arpu = df.groupby('Platform')['ARPU ($)'].mean().reset_index()
fig9 = px.bar(arpu, x='Platform', y='ARPU ($)',
              color='Platform', color_discrete_map=colors,
              title='Average Revenue Per User (ARPU) by Platform',
              text_auto='.2f')
fig9.update_layout(
    plot_bgcolor='white', paper_bgcolor='white',
    font=dict(family='Arial', size=13),
    title_font=dict(size=18, color='#1B4F72'),
    showlegend=False,
    yaxis=dict(gridcolor='#ECECEC', title='Average ARPU ($)'),
    xaxis=dict(title='Platform')
)
fig9.update_traces(marker_line_width=0, textposition='outside')
fig9.write_image('chart9_avg_arpu.png', width=800, height=500, scale=2)
print("Chart 9 saved!")

# ---- CHART 10: Correlation Heatmap ----
numeric_cols = df.select_dtypes(include='number')
corr = numeric_cols.corr().round(2)
fig10 = px.imshow(corr, text_auto=True, aspect='auto',
                  color_continuous_scale='RdBu_r',
                  title='Correlation Heatmap of All Numeric Columns')
fig10.update_layout(
    font=dict(family='Arial', size=11),
    title_font=dict(size=18, color='#1B4F72'),
    paper_bgcolor='white'
)
fig10.write_image('chart10_correlation_heatmap.png', width=1200, height=900, scale=2)
print("Chart 10 saved!")

print()
print("All 10 charts saved successfully!")
