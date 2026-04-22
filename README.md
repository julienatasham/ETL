# ETL Project: Multi-Source Data Pipeline (Activities 1 & 2)

## Overview

This project demonstrates a complete **ETL (Extract, Transform, Load) pipeline** using Python.

It includes:

- **Database ETL (MySQL)**
- **Multi-source data ingestion (CSV, Excel, XML, Parquet, APIs)**
- **Data transformation and enrichment**
- **Saving outputs to files and database**

---

## Activity 1: MySQL ETL

### Description

This script extracts data from a MySQL database (`bank_data`), transforms it, and loads it into:

- CSV file
- New MySQL table

### Code

```python
import pandas as pd
from sqlalchemy import create_engine
import os

os.makedirs("output", exist_ok=True)
os.makedirs("transformed", exist_ok=True)

engine = create_engine("mysql+pymysql://root:@localhost/bank_data")

df_raw = pd.read_sql("SELECT * FROM customers", con=engine)
df_raw.to_csv("output/customers_raw.csv", index=False)

df_transformed = df_raw.copy()
df_transformed['Is_Senior'] = df_transformed['age'] >= 40
df_transformed['account_balance_k'] = df_transformed['account_balance'] / 1000

df_transformed.to_csv("transformed/customers_transformed.csv", index=False)
df_transformed.to_sql('customers_transformed', con=engine, if_exists='replace', index=False)

engine.dispose()

Example Output
id,name,age,account_balance,account_type,country,Is_Senior,account_balance_k
1,Alice Johnson,30,5000.0,Savings,Kenya,False,5.0
2,Bob Smith,45,12000.5,Checking,USA,True,12.0005
3,Charlie Brown,25,2500.0,Savings,UK,False,2.5
4,Diana Prince,38,7800.75,Checking,Nigeria,False,7.80075
5,Ethan Hunt,50,20000.0,Savings,South Africa,True,20.


SQL Injection Awareness
The query used:
df_raw = pd.read_sql("SELECT * FROM customers", con=engine)
is safe because it has no user input.
For dynamic queries, always use parameterization:
from sqlalchemy import text
query = text("SELECT * FROM customers WHERE id = :id


Data Transformation (Activity 2)
Description

This script reads ingested files from output/ and transforms them into transformed/.

Transformations Applied
Data Source	Transformation
CSV	Uppercase + numeric scaling
Excel	Column summation
XML	Description length
Parquet	Numeric increment
Drinks	Consumption category


Code Example:
```python
air_df['Month'] = air_df['Month'].str.upper()
air_df[numeric_cols] = air_df[numeric_cols] * 2

Project Structure

ETL/
├─ activity_1_etl.py
├─ ingestion.py
├─ transform.py
├─ output/
├─ transformed/
├─ venv/
└─ README.md

How to Run
venv\Scripts\activate
python ingestion.py
python transform.py
python activity_1_etl.py

Dependencies
pip install pandas sqlalchemy pymysql openpyxl pyarrow lxml

SUMMARY
This project demonstrates:

End-to-end ETL pipeline
Multi-source data ingestion
Data transformation techniques
File-based and database loading
SQL best practices (injection awareness)
