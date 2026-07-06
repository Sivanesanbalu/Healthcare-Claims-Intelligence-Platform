import os
import pandas as pd

print("=" * 60)
print("Provider Risk Analytics")
print("=" * 60)

# -----------------------------------
# Load Fraud Dataset
# -----------------------------------

df = pd.read_csv("data/fraud/fraud_dataset.csv")

# -----------------------------------
# Provider Analytics
# -----------------------------------

provider = (
    df.groupby(
        ["Provider_ID", "Provider_Name"]
    )
    .agg(
        Total_Claims=("Claim_ID", "count"),
        Total_Claim_Amount=("Claim_Amount", "sum"),
        Average_Claim_Amount=("Claim_Amount", "mean"),
        Average_Paid_Amount=("Paid_Amount", "mean"),
        Fraud_Claims=("Fraud_Flag", "sum")
    )
    .reset_index()
)

# -----------------------------------
# Fraud Percentage
# -----------------------------------

provider["Fraud_Percentage"] = (
    provider["Fraud_Claims"]
    / provider["Total_Claims"]
) * 100

# -----------------------------------
# Risk Score (0-100)
# -----------------------------------

provider["Risk_Score"] = (
    provider["Fraud_Percentage"] * 0.7
    +
    (
        provider["Average_Claim_Amount"]
        /
        provider["Average_Claim_Amount"].max()
    ) * 30
)

provider["Risk_Score"] = provider["Risk_Score"].round(2)

# -----------------------------------
# Risk Category
# -----------------------------------

def category(score):

    if score >= 70:
        return "High"

    elif score >= 40:
        return "Medium"

    else:
        return "Low"


provider["Risk_Category"] = provider["Risk_Score"].apply(category)

# -----------------------------------
# Sort
# -----------------------------------

provider = provider.sort_values(
    "Risk_Score",
    ascending=False
)

# -----------------------------------
# Save
# -----------------------------------

os.makedirs(
    "results",
    exist_ok=True
)

provider.to_csv(
    "results/provider_risk.csv",
    index=False
)

# -----------------------------------
# Output
# -----------------------------------

print("\nTop 20 High Risk Providers\n")

print(
    provider.head(20)
)

print("\nProvider Summary")

print(provider["Risk_Category"].value_counts())

print("\nSaved")

print("results/provider_risk.csv")