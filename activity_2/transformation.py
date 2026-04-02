import pandas as pd
import os


# Setup input/output folders

input_folder = "output"
transformed_folder = "transformed"
os.makedirs(transformed_folder, exist_ok=True)

print("Starting data transformations...\n")


# 1. Transform airtravel CSV

try:
    air_df = pd.read_csv(os.path.join(input_folder, "airtravel_output.csv"))
    
    # Example transformation: convert all month names to uppercase
    air_df['Month'] = air_df['Month'].str.upper()
    
    # Example: multiply numeric columns by 2
    numeric_cols = air_df.select_dtypes(include='number').columns
    air_df[numeric_cols] = air_df[numeric_cols] * 2
    
    # Save transformed
    air_df.to_csv(os.path.join(transformed_folder, "airtravel_transformed.csv"), index=False)
    print("Airtravel CSV transformed successfully")

except Exception as e:
    print("Airtravel transformation error:", e)


# 2. Transform Excel file

try:
    excel_df = pd.read_excel(os.path.join(input_folder, "online_excel_output.xlsx"))
    
    # Example transformation: create a new calculated column
    excel_df['Sum_Cols'] = excel_df.sum(axis=1)
    
    # Save transformed
    excel_df.to_excel(os.path.join(transformed_folder, "online_excel_transformed.xlsx"), index=False)
    print("Excel file transformed successfully")

except Exception as e:
    print("Excel transformation error:", e)

# 3. Transform Drinks CSV

try:
    drinks_df = pd.read_csv(os.path.join(input_folder, "drinks_output.csv"))
    
    # Example transformation: categorize countries based on total_servings
    def category(row):
        if row['total_servings'] > 200:
            return "High"
        elif row['total_servings'] > 100:
            return "Medium"
        else:
            return "Low"
    
    drinks_df['Consumption_Category'] = drinks_df.apply(category, axis=1)
    
    # Save transformed
    drinks_df.to_csv(os.path.join(transformed_folder, "drinks_transformed.csv"), index=False)
    print("Drinks CSV transformed successfully")

except Exception as e:
    print("Drinks transformation error:", e)


# 4. Transform Parquet

try:
    parquet_df = pd.read_parquet(os.path.join(input_folder, "airtravel_output.parquet"))
    
    # Example: add 5 to all numeric columns
    numeric_cols = parquet_df.select_dtypes(include='number').columns
    parquet_df[numeric_cols] = parquet_df[numeric_cols] + 5
    
    # Save transformed
    parquet_df.to_parquet(os.path.join(transformed_folder, "airtravel_transformed.parquet"))
    print("Parquet file transformed successfully")

except Exception as e:
    print("Parquet transformation error:", e)

# 5. Transform XML

try:
    xml_df = pd.read_xml(os.path.join(input_folder, "simple_xml_output.xml"))
    
    # Example: add a boolean column if calories > 500 (if column exists)
    if 'calories' in xml_df.columns:
        xml_df['High_Calories'] = xml_df['calories'] > 500
    
    # Save transformed
    xml_df.to_xml(os.path.join(transformed_folder, "simple_xml_transformed.xml"), index=False)
    print("XML file transformed successfully")

except Exception as e:
    print("XML transformation error:", e)

print("\nAll transformations completed. Check the 'transformed/' folder.")