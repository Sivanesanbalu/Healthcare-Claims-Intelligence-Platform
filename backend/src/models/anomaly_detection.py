import os
import joblib
import pandas as pd

from sklearn.ensemble import IsolationForest

print("=" * 60)
print("Healthcare Claims Anomaly Detection")
print("=" * 60)

# ---------------------------------------
# Load Dataset
# ---------------------------------------

df = pd.read_csv("data/features/features_dataset.csv")

# ---------------------------------------
# Select Features
# ---------------------------------------

features = [

    "Claim_Amount",

    "Paid_Amount",

    "Patient_Claim_Count",

    "Provider_Claim_Count",

    "Provider_Avg_Claim",

    "Hospital_Claim_Count",

    "Hospital_Avg_Claim",

    "Insurance_Avg_Claim",

    "Claim_Difference",

    "Approval_Percentage"

]

X = df[features]

# ---------------------------------------
# Train Isolation Forest
# ---------------------------------------

model = IsolationForest(

    n_estimators=100,

    contamination=0.02,

    random_state=42

)

model.fit(X)

# ---------------------------------------
# Predict
# ---------------------------------------

prediction = model.predict(X)

df["Anomaly"] = prediction

df["Risk_Label"] = df["Anomaly"].map({

    -1: "High Risk",

     1: "Normal"

})

# ---------------------------------------
# Risk Score
# ---------------------------------------

score = model.decision_function(X)

df["Risk_Score"] = score

# ---------------------------------------
# Save Model
# ---------------------------------------

os.makedirs("models", exist_ok=True)

joblib.dump(

    model,

    "models/isolation_forest.pkl"

)

# ---------------------------------------
# Save Results
# ---------------------------------------

os.makedirs(

    "results",

    exist_ok=True

)

df.to_csv(

    "results/anomaly_results.csv",

    index=False

)

# ---------------------------------------
# Print Summary
# ---------------------------------------

print("\nModel Training Completed")

print("\nNormal Claims :",

      (df["Risk_Label"]=="Normal").sum())

print("High Risk Claims :",

      (df["Risk_Label"]=="High Risk").sum())

print("\nTop High Risk Claims")

print(

    df[df["Risk_Label"]=="High Risk"]

    [[

        "Claim_ID",

        "Claim_Amount",

        "Paid_Amount",

        "Provider_Name",

        "Hospital_Name",

        "Risk_Score"

    ]]

    .head(10)

)

print("\nSaved Model")

print("models/isolation_forest.pkl")

print("\nSaved Results")

print("results/anomaly_results.csv")