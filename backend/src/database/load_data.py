import pandas as pd
from db_config import engine

print("=" * 60)
print("Healthcare Claims ETL Pipeline")
print("=" * 60)

datasets = {

    "patients": "data/raw/patients.csv",

    "providers": "data/raw/providers.csv",

    "hospitals": "data/raw/hospitals.csv",

    "insurance": "data/raw/insurance.csv",

    "diagnosis": "data/raw/diagnosis.csv",

    "procedures": "data/raw/procedures.csv"

}

for table, path in datasets.items():

    print(f"\nLoading {table}...")

    df = pd.read_csv(path)

    df.columns = [c.lower() for c in df.columns]

    df.to_sql(

        table,

        engine,

        if_exists="append",

        index=False

    )

    print(f"{len(df):,} rows inserted.")

print("\n====================================")
print("ETL Completed Successfully!")
print("====================================")