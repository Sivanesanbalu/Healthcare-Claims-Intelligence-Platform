import os
import pandas as pd

print("=" * 60)
print("Duplicate Claim Detection Engine")
print("=" * 60)

# ---------------------------------------
# Load Fraud Dataset
# ---------------------------------------

df = pd.read_csv("data/fraud/fraud_dataset.csv")

# ---------------------------------------
# Find Duplicate Claims
# ---------------------------------------

duplicate_cols = [
    "Patient_ID",
    "Provider_ID",
    "Diagnosis_Code",
    "Procedure_Code",
    "Claim_Date",
    "Claim_Amount"
]

duplicates = df[
    df.duplicated(
        subset=duplicate_cols,
        keep=False
    )
].copy()

duplicates = duplicates.sort_values(
    duplicate_cols
)

# ---------------------------------------
# Add Duplicate Score
# ---------------------------------------

duplicates["Duplicate_Score"] = 100

duplicates["Investigation_Status"] = "Review Required"

# ---------------------------------------
# Save
# ---------------------------------------

os.makedirs("results", exist_ok=True)

duplicates.to_csv(
    "results/duplicate_claims.csv",
    index=False
)

# ---------------------------------------
# Summary
# ---------------------------------------

print(f"\nTotal Duplicate Claims : {len(duplicates):,}")

print("\nTop Duplicate Claims\n")

print(
    duplicates[
        [
            "Claim_ID",
            "Patient_ID",
            "Provider_ID",
            "Claim_Amount",
            "Claim_Date",
            "Fraud_Type"
        ]
    ].head(20)
)

print("\nSaved")

print("results/duplicate_claims.csv")