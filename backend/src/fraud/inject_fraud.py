import os
import random
import pandas as pd

print("=" * 60)
print("Healthcare Claims Fraud Injection Engine")
print("=" * 60)

# --------------------------------------------------
# Load Feature Dataset
# --------------------------------------------------

df = pd.read_csv("data/features/features_dataset.csv")

# Add fraud columns
df["Fraud_Flag"] = 0
df["Fraud_Type"] = "Normal"

# --------------------------------------------------
# 1. Duplicate Claims (2%)
# --------------------------------------------------

duplicate_count = int(len(df) * 0.02)

duplicate_rows = df.sample(
    n=duplicate_count,
    random_state=42
).copy()

duplicate_rows["Fraud_Flag"] = 1
duplicate_rows["Fraud_Type"] = "Duplicate Claim"

# Give new Claim IDs
duplicate_rows["Claim_ID"] = [
    f"DUP{i:06}"
    for i in range(1, duplicate_count + 1)
]

df = pd.concat(
    [df, duplicate_rows],
    ignore_index=True
)

print(f"Duplicate Claims Added : {duplicate_count}")

# --------------------------------------------------
# 2. High Amount Fraud (1%)
# --------------------------------------------------

high_amount = df.sample(
    n=int(len(df) * 0.01),
    random_state=1
).index

df.loc[high_amount, "Claim_Amount"] *= 8

df.loc[high_amount, "Fraud_Flag"] = 1
df.loc[high_amount, "Fraud_Type"] = "Inflated Claim"

print(f"Inflated Claims Added : {len(high_amount)}")

# --------------------------------------------------
# 3. Frequent Patient Fraud
# --------------------------------------------------

fraud_patients = random.sample(
    list(df["Patient_ID"].unique()),
    50
)

for patient in fraud_patients:

    idx = df[df["Patient_ID"] == patient].index

    df.loc[idx, "Fraud_Flag"] = 1
    df.loc[idx, "Fraud_Type"] = "Frequent Patient"

print(f"Fraud Patients : {len(fraud_patients)}")

# --------------------------------------------------
# 4. Fraud Providers
# --------------------------------------------------

fraud_providers = random.sample(
    list(df["Provider_ID"].unique()),
    25
)

for provider in fraud_providers:

    idx = df[df["Provider_ID"] == provider].index

    df.loc[idx, "Fraud_Flag"] = 1
    df.loc[idx, "Fraud_Type"] = "Fraud Provider"

print(f"Fraud Providers : {len(fraud_providers)}")

# --------------------------------------------------
# Save Dataset
# --------------------------------------------------

os.makedirs("data/fraud", exist_ok=True)

df.to_csv(
    "data/fraud/fraud_dataset.csv",
    index=False
)

print("\n=======================================")
print("Fraud Dataset Generated Successfully!")
print("=======================================")

print(f"Rows : {len(df):,}")

print("\nFraud Summary")

print(df["Fraud_Type"].value_counts())

print("\nSaved to")

print("data/fraud/fraud_dataset.csv")