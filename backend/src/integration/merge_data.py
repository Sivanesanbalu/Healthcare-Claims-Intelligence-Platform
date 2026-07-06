import os
import pandas as pd

print("=" * 60)
print("Healthcare Claims Data Integration")
print("=" * 60)

# -----------------------------
# Load all datasets
# -----------------------------

patients = pd.read_csv("data/raw/patients.csv")

providers = pd.read_csv("data/raw/providers.csv")

hospitals = pd.read_csv("data/raw/hospitals.csv")

insurance = pd.read_csv("data/raw/insurance.csv")

diagnosis = pd.read_csv(
    "data/raw/diagnosis.csv",
    dtype={"Diagnosis_Code": str}
)

procedures = pd.read_csv(
    "data/raw/procedures.csv",
    dtype={"Procedure_Code": str}
)

claims = pd.read_csv(
    "data/raw/claims.csv",
    dtype={
        "Diagnosis_Code": str,
        "Procedure_Code": str
    }
)

print("\nDatasets Loaded Successfully!")

# -----------------------------
# Merge Patients
# -----------------------------

merged = claims.merge(
    patients,
    on="Patient_ID",
    how="left"
)

# -----------------------------
# Merge Providers
# -----------------------------

merged = merged.merge(
    providers,
    on="Provider_ID",
    how="left"
)

# -----------------------------
# Merge Hospitals
# -----------------------------

merged = merged.merge(
    hospitals,
    on="Hospital_ID",
    how="left"
)

# -----------------------------
# Merge Insurance
# -----------------------------

merged = merged.merge(
    insurance,
    on="Insurance_ID",
    how="left"
)

# -----------------------------
# Merge Diagnosis
# -----------------------------

merged = merged.merge(
    diagnosis,
    on="Diagnosis_Code",
    how="left"
)

# -----------------------------
# Merge Procedures
# -----------------------------

merged = merged.merge(
    procedures,
    on="Procedure_Code",
    how="left"
)

# -----------------------------
# Create processed folder
# -----------------------------

os.makedirs("data/processed", exist_ok=True)

# -----------------------------
# Save dataset
# -----------------------------

merged.to_csv(
    "data/processed/analytics_dataset.csv",
    index=False
)

print("\n========================================")
print("Analytics Dataset Created Successfully!")
print("========================================")

print(f"\nRows    : {len(merged):,}")
print(f"Columns : {len(merged.columns)}")

print("\nColumns:")

for col in merged.columns:
    print("-", col)

print("\nFirst 5 Rows:\n")
print(merged.head())