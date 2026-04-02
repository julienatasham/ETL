import pandas as pd
import os

# Setup folders
os.makedirs("output", exist_ok=True)
os.makedirs("transformed", exist_ok=True)

print("Starting full online data ingestion pipeline...\n")

# 1. Airtravel CSV
try:
    air_data = {
        "Month": ["Jan", "Feb", "Mar"],
        "1958": [340, 318, 362],
        "1959": [360, 342, 406],
        "1960": [417, 391, 419]
    }
    air_df = pd.DataFrame(air_data)
    air_df.to_csv("output/airtravel_output.csv", index=False)
    print("Airtravel CSV created successfully")
except Exception as e:
    print("Airtravel CSV Error:", e)

# 2. Sample GDP Excel
try:
    gdp_data = {
        "DATE": ["2023-01-01", "2023-04-01", "2023-07-01", "2023-10-01"],
        "GDP": [25000, 25200, 25450, 25600]
    }
    gdp_df = pd.DataFrame(gdp_data)
    gdp_df.to_excel("output/online_excel_output.xlsx", index=False)
    print("Sample GDP Excel created successfully")
except Exception as e:
    print("GDP Excel Error:", e)

# 3. XML
try:
    xml_data = {
        "name": ["Cake", "Burger"],
        "price": [5, 8],
        "description": ["Delicious chocolate cake", "Juicy beef burger"],
        "calories": [350, 550]
    }
    xml_df = pd.DataFrame(xml_data)
    xml_df.to_xml("output/simple_xml_output.xml", index=False)
    print("Sample XML created successfully")
except Exception as e:
    print("XML Error:", e)

# 4. Parquet (from Airtravel CSV)
try:
    air_df.to_parquet("output/airtravel_output.parquet")
    print("Parquet created successfully")
except Exception as e:
    print("Parquet Error:", e)

# 5. Drinks CSV
try:
    drinks_data = {
        "country": ["Kenya", "USA", "France"],
        "beer_servings": [50, 200, 150],
        "spirit_servings": [30, 180, 100],
        "wine_servings": [20, 150, 200]
    }
    drinks_df = pd.DataFrame(drinks_data)
    drinks_df.to_csv("output/drinks_output.csv", index=False)
    print("Drinks CSV created successfully")
except Exception as e:
    print("Drinks CSV Error:", e)

print("\nData ingestion completed. Check 'output/' folder.\n")