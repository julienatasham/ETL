
# ACTIVITY 3: MONGODB ETL PIPELINE
# Urban Mobility + Financial Stress Dataset
from pymongo import MongoClient
import random
import pandas as pd
import os


# 1 OUTPUT FOLDERS 
raw_path = r"C:\Users\USER\OneDrive\Desktop\projects\ETL\output"
clean_path = r"C:\Users\USER\OneDrive\Desktop\projects\ETL\transformed"

os.makedirs(raw_path, exist_ok=True)
os.makedirs(clean_path, exist_ok=True)


# 2. CONNECT TO MONGODB
client = MongoClient("mongodb://localhost:27017/")

db = client["nairobi_urban_economy"]

raw_collection = db["mobility_finance_signals"]
clean_collection = db["mobility_finance_signals_cleaned"]


# 3. SYNTHETIC RAW DATA
banks = ["KCB", "Equity Bank", "Co-op Bank", "Absa Kenya", "NCBA Bank"]
zones = ["CBD", "Westlands", "Eastlands", "Kilimani", "Industrial Area"]

data = []

for year in range(2018, 2024):
    for month in range(1, 13):
        for zone in zones:
            data.append({
                "year": year,
                "month": month,
                "zone": zone,

                "bank_activity_index": round(random.uniform(50, 120), 2),
                "loan_default_pressure": round(random.uniform(0.5, 5.0), 2),
                "inflation_proxy": round(random.uniform(4.0, 9.0), 2),

                "traffic_congestion_score": round(random.uniform(20, 95), 2),
                "public_transport_usage": round(random.uniform(1000, 10000), 0),

                "dominant_bank": random.choice(banks)
            })

# 4. LOAD RAW DATA INTO MONGODB
raw_collection.delete_many({})  # reset raw layer
insert_result = raw_collection.insert_many(data)

print(f"\n✔ Raw data inserted: {len(insert_result.inserted_ids)} records")


# 5. SAVE RAW DATA TO OUTPUT FOLDER
raw_output_file = os.path.join(raw_path, "nairobi_urban_eco_raw.csv")

pd.DataFrame(data).to_csv(raw_output_file, index=False)

print("\n✔ Raw dataset saved to output folder")
print("Location:", raw_output_file)


# 6. EXTRACT FROM MONGODB
raw_data = list(raw_collection.find())

for doc in raw_data:
    doc.pop("_id", None)

df = pd.DataFrame(raw_data)


# 7. TRANSFORMATION LAYER

df.columns = [c.lower().strip() for c in df.columns]

# Economic stress index
df["economic_stress_index"] = (
    df["loan_default_pressure"] * 0.4 +
    df["inflation_proxy"] * 0.3 +
    df["traffic_congestion_score"] * 0.3
)

# Mobility efficiency
df["mobility_efficiency"] = df["public_transport_usage"] / (df["traffic_congestion_score"] + 1)

# Bank activity classification
df["bank_activity_level"] = pd.cut(
    df["bank_activity_index"],
    bins=[0, 70, 100, 150],
    labels=["low", "medium", "high"]
)

# Time feature
df["date"] = pd.to_datetime(
    df["year"].astype(str) + "-" + df["month"].astype(str) + "-01"
)

df = df.sort_values(by=["date", "zone"])


# 8. LOAD CLEAN DATA INTO MONGODB
clean_collection.delete_many({})  # reset clean layer

clean_data = df.to_dict(orient="records")
clean_collection.insert_many(clean_data)

print("\n✔ Clean data stored in MongoDB")


# 9. SAVE TRANSFORMED DATA TO FOLDER
clean_output_file = os.path.join(clean_path, "nairobi_urban_eco_clean.csv")

df.to_csv(clean_output_file, index=False)

print("\n✔ Transformed dataset saved to transformed folder")
print("Location:", clean_output_file)

# 10. VALIDATION CHECKS
print("\n--- ETL COMPLETE ---")

print(f"Raw records in MongoDB: {raw_collection.count_documents({})}")
print(f"Clean records in MongoDB: {clean_collection.count_documents({})}")

print("\nSample cleaned record:")
print(clean_collection.find_one())

print("\nCollections in database:")
print(db.list_collection_names())