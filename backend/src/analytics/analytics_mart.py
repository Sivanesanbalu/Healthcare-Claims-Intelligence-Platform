import os
import pandas as pd

print("=" * 60)
print("Healthcare Analytics Data Mart")
print("=" * 60)

df = pd.read_csv("data/fraud/fraud_dataset.csv")

os.makedirs("results", exist_ok=True)

# --------------------------------------------------
# Provider Summary
# --------------------------------------------------

provider = (
    df.groupby(["Provider_ID", "Provider_Name"])
      .agg(
          Total_Claims=("Claim_ID", "count"),
          Total_Amount=("Claim_Amount", "sum"),
          Avg_Claim=("Claim_Amount", "mean"),
          Fraud_Claims=("Fraud_Flag", "sum")
      )
      .reset_index()
)

provider.to_csv(
    "results/provider_summary.csv",
    index=False
)

# --------------------------------------------------
# Hospital Summary
# --------------------------------------------------

hospital = (
    df.groupby(["Hospital_ID", "Hospital_Name"])
      .agg(
          Total_Claims=("Claim_ID", "count"),
          Total_Amount=("Claim_Amount", "sum"),
          Avg_Claim=("Claim_Amount", "mean"),
          Fraud_Claims=("Fraud_Flag", "sum")
      )
      .reset_index()
)

hospital.to_csv(
    "results/hospital_summary.csv",
    index=False
)

# --------------------------------------------------
# Patient Summary
# --------------------------------------------------

patient = (
    df.groupby(["Patient_ID"])
      .agg(
          Total_Claims=("Claim_ID", "count"),
          Total_Amount=("Claim_Amount", "sum"),
          Fraud_Claims=("Fraud_Flag", "sum")
      )
      .reset_index()
)

patient.to_csv(
    "results/patient_summary.csv",
    index=False
)

# --------------------------------------------------
# Insurance Summary
# --------------------------------------------------

insurance = (
    df.groupby("Insurance_Company")
      .agg(
          Total_Claims=("Claim_ID", "count"),
          Total_Amount=("Claim_Amount", "sum")
      )
      .reset_index()
)

insurance.to_csv(
    "results/insurance_summary.csv",
    index=False
)

# --------------------------------------------------
# Monthly Summary
# --------------------------------------------------

df["Claim_Date"] = pd.to_datetime(df["Claim_Date"])

df["YearMonth"] = df["Claim_Date"].dt.to_period("M").astype(str)

monthly = (
    df.groupby("YearMonth")
      .agg(
          Total_Claims=("Claim_ID", "count"),
          Total_Amount=("Claim_Amount", "sum"),
          Fraud_Claims=("Fraud_Flag", "sum")
      )
      .reset_index()
)

monthly.to_csv(
    "results/monthly_summary.csv",
    index=False
)

# --------------------------------------------------
# Fraud Summary
# --------------------------------------------------

fraud = (
    df.groupby("Fraud_Type")
      .agg(
          Total=("Claim_ID", "count")
      )
      .reset_index()
)

fraud.to_csv(
    "results/fraud_summary.csv",
    index=False
)

print("\nData Mart Created Successfully\n")

print("Generated Tables")

print("✓ provider_summary.csv")
print("✓ hospital_summary.csv")
print("✓ patient_summary.csv")
print("✓ insurance_summary.csv")
print("✓ monthly_summary.csv")
print("✓ fraud_summary.csv")