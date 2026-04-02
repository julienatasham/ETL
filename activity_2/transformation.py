import pandas as pd
import os

# Folders
input_folder = "output"
transformed_folder = "transformed"
os.makedirs(transformed_folder, exist_ok=True)

print("Starting data transformations...\n")

# 1. Airtravel CSV
try:
    air_df = pd.read_csv(os.path.join(input_folder, "airtravel_output.csv"))
    air_df['Month'] = air_df['Month'].str.upper()
    numeric_cols = air_df.select_dtypes(include='number').columns
    air_df[numeric_cols] = air_df[numeric_cols] * 2
    air_df.to_csv(os.path.join(transformed_folder, "airtravel_transformed.csv"), index=False)
    print("Airtravel CSV transformed successfully")
except Exception as e:
    print("Airtravel transformation error:", e)

# 2. FRED GDP Excel
try:
    gdp_df = pd.read_excel(os.path.join(input_folder, "online_excel_output.xlsx"))
    if 'DATE' in gdp_df.columns and 'GDP' in gdp_df.columns:
        gdp_df = gdp_df.rename(columns={'GDP': 'GDP_USD'})
        gdp_df['Date'] = pd.to_datetime(gdp_df['DATE'], errors='coerce')
        gdp_df = gdp_df.dropna(subset=['Date', 'GDP_USD']).sort_values('Date')
        gdp_df['QoQ_Growth'] = gdp_df['GDP_USD'].pct_change()
        gdp_df['YoY_Growth'] = gdp_df['GDP_USD'].pct_change(4)
        gdp_df['Negative_Growth'] = gdp_df['QoQ_Growth'] < 0
        gdp_df.to_excel(os.path.join(transformed_folder, "fred_gdp_transformed.xlsx"), index=False)
        print("FRED GDP transformed successfully")
    else:
        print("Columns 'DATE' and 'GDP' not found in Excel")
except Exception as e:
    print("Excel transformation error:", e)

# 3. XML
try:
    xml_df = pd.read_xml(os.path.join(input_folder, "simple_xml_output.xml"))
    if 'description' in xml_df.columns:
        xml_df['description_length'] = xml_df['description'].apply(lambda x: len(x) if pd.notnull(x) else 0)
    xml_df.to_xml(os.path.join(transformed_folder, "simple_xml_transformed.xml"), index=False)
    print("XML file transformed successfully")
except Exception as e:
    print("XML transformation error:", e)

# 4. Parquet (Airtravel)
try:
    parquet_df = pd.read_parquet(os.path.join(input_folder, "data_airtravel.parquet"))
    numeric_cols = parquet_df.select_dtypes(include='number').columns
    parquet_df[numeric_cols] = parquet_df[numeric_cols] + 10
    parquet_df.to_parquet(os.path.join(transformed_folder, "airtravel_transformed.parquet"))
    print("Parquet file transformed successfully")
except Exception as e:
    print("Parquet transformation error:", e)

# 5. Drinks CSV
try:
    drinks_df = pd.read_csv(os.path.join(input_folder, "drinks_output.csv"))
    drinks_df['total_servings'] = drinks_df['wine_servings'] + drinks_df['beer_servings'] + drinks_df['spirit_servings']
    def category(row):
        if row['total_servings'] > 200:
            return "High"
        elif row['total_servings'] > 100:
            return "Medium"
        else:
            return "Low"
    drinks_df['Consumption_Category'] = drinks_df.apply(category, axis=1)
    drinks_df.to_csv(os.path.join(transformed_folder, "drinks_transformed.csv"), index=False)
    print("Drinks CSV transformed successfully")
except Exception as e:
    print("Drinks transformation error:", e)

print("\nAll transformations completed. Check the 'transformed/' folder.")