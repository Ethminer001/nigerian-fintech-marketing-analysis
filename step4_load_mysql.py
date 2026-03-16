import pandas as pd
import mysql.connector

# Load clean dataset
df = pd.read_excel('google_vs_facebook_ads_CLEAN.xlsx')
print(f"Dataset loaded: {len(df)} rows")

# Clean column names - remove spaces and special characters
df.columns = df.columns.str.replace(' ', '_')\
                       .str.replace('(', '')\
                       .str.replace(')', '')\
                       .str.replace('$', 'USD')\
                       .str.replace('%', 'PCT')

print("Columns after cleaning:")
print(df.columns.tolist())

# Connect to MySQL
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='123456789',
    database='moniepoint_marketing'
)
print("Connected to MySQL!")

cursor = conn.cursor()

# Drop table if exists and recreate
cursor.execute("DROP TABLE IF EXISTS campaigns")

create_table = """
CREATE TABLE campaigns (
    Campaign_ID VARCHAR(20),
    Month VARCHAR(20),
    Platform VARCHAR(20),
    Industry VARCHAR(50),
    Campaign_Type VARCHAR(50),
    Budget_USD FLOAT,
    CPM_USD FLOAT,
    Impressions BIGINT,
    CTR FLOAT,
    Clicks BIGINT,
    Conversion_Rate FLOAT,
    Customers_Acquired BIGINT,
    ARPU_USD FLOAT,
    Revenue_USD FLOAT,
    Ad_Spend_USD FLOAT,
    Profit_USD FLOAT,
    ROI_PCT FLOAT,
    CPC_USD FLOAT,
    CPA_USD FLOAT,
    Audience_Reach BIGINT
)
"""
cursor.execute(create_table)
print("Table created!")

# Insert data row by row
inserted = 0
for _, row in df.iterrows():
    insert_query = """
    INSERT INTO campaigns VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
    )
    """
    cursor.execute(insert_query, tuple(row))
    inserted += 1

conn.commit()
print(f"Inserted {inserted} rows successfully!")

# Verify
cursor.execute("SELECT COUNT(*) FROM campaigns")
print(f"Total rows in MySQL: {cursor.fetchone()[0]}")

cursor.execute("SELECT Campaign_ID, Platform, Industry, Profit_USD FROM campaigns LIMIT 5")
print("\nFirst 5 rows:")
for row in cursor.fetchall():
    print(row)

conn.close()
print("\nDone! Open MySQL Workbench to start writing your queries!")