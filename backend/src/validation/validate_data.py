import pandas as pd

# Load claims
claims = pd.read_csv("data/raw/claims.csv")

print("=" * 60)
print("Healthcare Claims Validation Report")
print("=" * 60)

print(f"\nTotal Records : {len(claims):,}")

print("\nMissing Values")
print(claims.isnull().sum())

print("\nDuplicate Claim IDs")
print(claims["Claim_ID"].duplicated().sum())

print("\nNegative Claim Amount")
print((claims["Claim_Amount"] < 0).sum())

print("\nPaid Amount > Claim Amount")
print((claims["Paid_Amount"] > claims["Claim_Amount"]).sum())

print("\nClaim Status Distribution")
print(claims["Status"].value_counts())

print("\nClaim Type Distribution")
print(claims["Claim_Type"].value_counts())

print("\nSummary Statistics")
print(claims.describe())