import pandas as pd
from sqlalchemy import create_engine
import os


# 1. Setup folders

os.makedirs("output", exist_ok=True)
os.makedirs("transformed", exist_ok=True)

# 2. Database connection

# If your MySQL user has no password
db_user = 'root'          
db_password = ''           
db_host = 'localhost'
db_name = 'bank_data'

engine = create_engine(f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}")


# 3. Extract data

query = "SELECT * FROM customers"
df_raw = pd.read_sql(query, con=engine)

# Save raw data
df_raw.to_csv(os.path.join("output", "customers_raw.csv"), index=False)
print("Raw data extracted:")
print(df_raw.head())


# 4. Transform data

df_transformed = df_raw.copy()
# Flag senior customers
df_transformed['Is_Senior'] = df_transformed['age'] >= 40
# Convert balance to thousands
df_transformed['account_balance_k'] = df_transformed['account_balance'] / 1000

# Save transformed data
df_transformed.to_csv(os.path.join("transformed", "customers_transformed.csv"), index=False)
print("\nTransformed data:")
print(df_transformed.head())

df_transformed.to_sql('customers_transformed', con=engine, if_exists='replace', index=False)

# 5. Close connection

engine.dispose()
input("\nPress Enter to exit...")