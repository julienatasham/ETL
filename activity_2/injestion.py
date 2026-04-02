import pandas as pd
import os


# Setup output folder

os.makedirs("output", exist_ok=True)
print("Starting full online data ingestion pipeline...\n")


# 1. CSV from GitHub

try:
    url_csv = "https://people.sc.fsu.edu/~jburkardt/data/csv/airtravel.csv"
    csv_df = pd.read_csv(url_csv)
    print("CSV Loaded Successfully")
    print(csv_df.head())

    # Transformation example: rename columns
    csv_df.columns = [col.strip() for col in csv_df.columns]

    # Save
    csv_df.to_csv("output/airtravel_output.csv", index=False)

except Exception as e:
    print("CSV Error:", e)


# 2. Excel from Internet

try:
    url_excel = "https://file-examples.com/wp-content/uploads/2017/02/file_example_XLS_10.xls"
    excel_df = pd.read_excel(url_excel)
    print("\nExcel Loaded Successfully")
    print(excel_df.head())

    # Transformation example: create a new column
    excel_df['Double_Col1'] = excel_df[excel_df.columns[0]] * 2

    # Save
    excel_df.to_excel("output/online_excel_output.xlsx", index=False)

except Exception as e:
    print("Excel Error:", e)


# 3. XML from Internet

try:
    url_xml = "https://www.w3schools.com/xml/simple.xml"
    xml_df = pd.read_xml(url_xml)
    print("\nXML Loaded Successfully")
    print(xml_df.head())

    # Transformation: create a new column indicating short or long description
    xml_df['description_length'] = xml_df['description'].apply(lambda x: len(x) if pd.notnull(x) else 0)

    # Save
    xml_df.to_xml("output/simple_xml_output.xml", index=False)

except Exception as e:
    print("XML Error:", e)


# 4. Parquet from CSV online

try:
    # Use the CSV loaded earlier (airtravel) to create Parquet
    csv_df.to_parquet("data_airtravel.parquet")

    parquet_df = pd.read_parquet("data_airtravel.parquet")
    print("\nParquet Loaded Successfully")
    print(parquet_df.head())

    # Transformation: add 10 to all numeric values if possible
    numeric_cols = parquet_df.select_dtypes(include='number').columns
    parquet_df[numeric_cols] = parquet_df[numeric_cols] + 10

    # Save
    parquet_df.to_parquet("output/airtravel_output.parquet")

except Exception as e:
    print("Parquet Error:", e)


# 5. Another CSV from Internet

try:
    url_csv2 = "https://raw.githubusercontent.com/fivethirtyeight/data/master/alcohol-consumption/drinks.csv"
    drinks_df = pd.read_csv(url_csv2)
    print("\nDrinks CSV Loaded Successfully")
    print(drinks_df.head())

    # Transformation: create a total alcohol servings column
    drinks_df['total_servings'] = drinks_df['wine_servings'] + drinks_df['beer_servings'] + drinks_df['spirit_servings']

    # Save
    drinks_df.to_csv("output/drinks_output.csv", index=False)

except Exception as e:
    print("Drinks CSV Error:", e)

print("\nFull online data ingestion completed. Check the 'output/' folder for all processed files.")