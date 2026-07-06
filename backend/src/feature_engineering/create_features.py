import os
import pandas as pd

# -----------------------------------
# Load Dataset
# -----------------------------------

df = pd.read_csv("data/processed/analytics_dataset.csv")

print("=" * 60)
print("Healthcare Claims Feature Engineering")
print("=" * 60)

# -----------------------------------
# Patient Features
# -----------------------------------

patient_claim_count = (
    df.groupby("Patient_ID")
    .size()
    .rename("Patient_Claim_Count")
)

df = df.merge(
    patient_claim_count,
    on="Patient_ID"
)

# -----------------------------------
# Provider Features
# -----------------------------------

provider_claim_count = (
    df.groupby("Provider_ID")
    .size()
    .rename("Provider_Claim_Count")
)

provider_avg_claim = (
    df.groupby("Provider_ID")["Claim_Amount"]
    .mean()
    .rename("Provider_Avg_Claim")
)

df = df.merge(
    provider_claim_count,
    on="Provider_ID"
)

df = df.merge(
    provider_avg_claim,
    on="Provider_ID"
)

# -----------------------------------
# Hospital Features
# -----------------------------------

hospital_claim_count = (
    df.groupby("Hospital_ID")
    .size()
    .rename("Hospital_Claim_Count")
)

hospital_avg_claim = (
    df.groupby("Hospital_ID")["Claim_Amount"]
    .mean()
    .rename("Hospital_Avg_Claim")
)

df = df.merge(
    hospital_claim_count,
    on="Hospital_ID"
)

df = df.merge(
    hospital_avg_claim,
    on="Hospital_ID"
)

# -----------------------------------
# Insurance Features
# -----------------------------------

insurance_avg = (
    df.groupby("Insurance_ID")["Claim_Amount"]
    .mean()
    .rename("Insurance_Avg_Claim")
)

df = df.merge(
    insurance_avg,
    on="Insurance_ID"
)

# -----------------------------------
# Claim Difference
# -----------------------------------

df["Claim_Difference"] = (
    df["Claim_Amount"] -
    df["Paid_Amount"]
)

# -----------------------------------
# Approval Percentage
# -----------------------------------

df["Approval_Percentage"] = (
    df["Paid_Amount"] /
    df["Claim_Amount"]
) * 100

# -----------------------------------
# Save Feature Dataset
# -----------------------------------

os.makedirs(
    "data/features",
    exist_ok=True
)

df.to_csv(
    "data/features/features_dataset.csv",
    index=False
)

print("\nFeature Engineering Completed")

print(f"\nRows : {len(df):,}")

print(f"Columns : {len(df.columns)}")

print("\nNew Features Added")

new_cols = [

    "Patient_Claim_Count",

    "Provider_Claim_Count",

    "Provider_Avg_Claim",

    "Hospital_Claim_Count",

    "Hospital_Avg_Claim",

    "Insurance_Avg_Claim",

    "Claim_Difference",

    "Approval_Percentage"

]

for c in new_cols:
    print("✓", c)

print("\nDataset Saved")

print("data/features/features_dataset.csv")