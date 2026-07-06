import os
import pandas as pd
import matplotlib.pyplot as plt

# Create output folder
os.makedirs("reports/figures", exist_ok=True)

# Load analytics dataset
df = pd.read_csv("data/processed/analytics_dataset.csv")

print("=" * 60)
print("Healthcare Claims EDA")
print("=" * 60)

# -------------------------------------------------
# Dataset Information
# -------------------------------------------------

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())

print("\nMissing Values")
print(df.isnull().sum())

# -------------------------------------------------
# Basic KPIs
# -------------------------------------------------

print("\n========== BUSINESS KPIs ==========")

print(f"Total Claims        : {len(df):,}")

print(f"Total Claim Amount  : ₹{df['Claim_Amount'].sum():,.2f}")

print(f"Total Paid Amount   : ₹{df['Paid_Amount'].sum():,.2f}")

print(f"Average Claim Amount: ₹{df['Claim_Amount'].mean():,.2f}")

print(f"Maximum Claim       : ₹{df['Claim_Amount'].max():,.2f}")

print(f"Minimum Claim       : ₹{df['Claim_Amount'].min():,.2f}")

# -------------------------------------------------
# Status Distribution
# -------------------------------------------------

status = df["Status"].value_counts()

print("\nStatus Distribution")
print(status)

plt.figure(figsize=(8,5))

status.plot(kind="bar")

plt.title("Claim Status Distribution")

plt.xlabel("Status")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("reports/figures/status_distribution.png")

plt.close()

# -------------------------------------------------
# Claim Type Distribution
# -------------------------------------------------

claim_type = df["Claim_Type"].value_counts()

plt.figure(figsize=(8,5))

claim_type.plot(kind="pie", autopct="%1.1f%%")

plt.ylabel("")

plt.title("Claim Type Distribution")

plt.tight_layout()

plt.savefig("reports/figures/claim_type_distribution.png")

plt.close()

# -------------------------------------------------
# Top Hospitals
# -------------------------------------------------

top_hospitals = (
    df.groupby("Hospital_Name")["Claim_Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop Hospitals")
print(top_hospitals)

plt.figure(figsize=(12,6))

top_hospitals.plot(kind="bar")

plt.title("Top 10 Hospitals by Claim Amount")

plt.ylabel("Claim Amount")

plt.tight_layout()

plt.savefig("reports/figures/top_hospitals.png")

plt.close()

# -------------------------------------------------
# Top Providers
# -------------------------------------------------

top_providers = (
    df.groupby("Provider_Name")["Claim_Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,6))

top_providers.plot(kind="bar")

plt.title("Top Providers by Claim Amount")

plt.tight_layout()

plt.savefig("reports/figures/top_providers.png")

plt.close()

# -------------------------------------------------
# Top Diagnosis
# -------------------------------------------------

diagnosis = df["Diagnosis"].value_counts().head(10)

plt.figure(figsize=(12,6))

diagnosis.plot(kind="bar")

plt.title("Top Diagnosis")

plt.tight_layout()

plt.savefig("reports/figures/top_diagnosis.png")

plt.close()

# -------------------------------------------------
# Top Procedures
# -------------------------------------------------

procedure = df["Procedure_Name"].value_counts().head(10)

plt.figure(figsize=(12,6))

procedure.plot(kind="bar")

plt.title("Top Procedures")

plt.tight_layout()

plt.savefig("reports/figures/top_procedures.png")

plt.close()

print("\nEDA Completed Successfully!")

print("\nCharts saved in:")

print("reports/figures/")