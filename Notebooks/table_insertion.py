import pandas as pd
import sqlite3
import mysql.connector

df = pd.read_csv(r'D:\Sales_Analysis\data\online_retail_clean.csv')
conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Thehero2004",
    database = "sales_analysis",
)

cursor = conn.cursor()

# Step 3: Create Table in MySQL
create_query = """
CREATE TABLE IF NOT EXISTS retail (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice FLOAT,
    CustomerID VARCHAR(20),
    Country VARCHAR(50),
    TotalPrice FLOAT,
    Year VARCHAR(10),
    Month VARCHAR(10),
    Day VARCHAR(50),
    Hour INT
);
"""
cursor.execute(create_query)

# Step 4: Insert Data
insert_query = """
INSERT INTO retail (
    InvoiceNo, StockCode, Description, Quantity, InvoiceDate, 
    UnitPrice, CustomerID, Country, TotalPrice, Year,Month,Day, Hour
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,%s,%s)
"""

data_tuples = list(df.itertuples(index=False, name=None))
cursor.executemany(insert_query, data_tuples)
conn.commit()

print(f"{cursor.rowcount} rows inserted successfully.")

# Close connection
cursor.close()
conn.close()

cols = df.columns.tolist()
print(cols)