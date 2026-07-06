import pandas as pd
from sqlalchemy import text
from db_config import engine

print("=" * 60)
print("Healthcare Claims ETL")
print("=" * 60)

# --------------------------------------
# Load Fraud Dataset
# --------------------------------------

df = pd.read_csv("data/fraud/fraud_dataset.csv")

print(f"Records Found : {len(df):,}")

# --------------------------------------
# Keep Only Database Columns
# --------------------------------------

claims = df[
    [
        "Claim_ID",
        "Patient_ID",
        "Provider_ID",
        "Hospital_ID",
        "Insurance_ID",
        "Diagnosis_Code",
        "Procedure_Code",
        "Claim_Amount",
        "Paid_Amount",
        "Claim_Date",
        "Status",
        "Claim_Type",
        "Fraud_Flag",
        "Fraud_Type",
    ]
].copy()

claims.columns = [
    c.lower()
    for c in claims.columns
]

claims["claim_date"] = pd.to_datetime(
    claims["claim_date"]
)

claims["fraud_flag"] = (
    claims["fraud_flag"]
    .astype(bool)
)

# --------------------------------------
# Remove Existing Data (Optional)
# --------------------------------------

with engine.begin() as conn:

    conn.execute(text("TRUNCATE TABLE claims;"))

# --------------------------------------
# Insert into PostgreSQL
# --------------------------------------

claims.to_sql(
    "claims",
    engine,
    if_exists="append",
    index=False,
    method="multi",
    chunksize=5000
)

print("\n===================================")
print("Claims Loaded Successfully!")
print("===================================")

print(f"Inserted : {len(claims):,} rows")