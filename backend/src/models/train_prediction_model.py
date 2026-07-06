import os
import joblib
import pandas as pd

from sklearn.ensemble import IsolationForest

print("=" * 60)
print("Healthcare Claims Prediction Model")
print("=" * 60)

# ------------------------------------------
# Load Dataset
# ------------------------------------------

df = pd.read_csv("data/features/features_dataset.csv")

# ------------------------------------------
# Create Patient Age
# (Temporary because dataset doesn't have Age)
# ------------------------------------------

if "Age" not in df.columns:
    import numpy as np
    np.random.seed(42)
    df["Age"] = np.random.randint(18, 90, len(df))

# ------------------------------------------
# Create Length of Stay
# ------------------------------------------

if "Length_of_Stay" not in df.columns:
    import numpy as np
    np.random.seed(42)
    df["Length_of_Stay"] = np.random.randint(1, 15, len(df))

# ------------------------------------------
# Select Features
# ------------------------------------------

features = [

    "Claim_Amount",

    "Paid_Amount",

    "Age",

    "Length_of_Stay"

]

X = df[features]

print("\nTraining Features")
print(features)

# ------------------------------------------
# Train Model
# ------------------------------------------

model = IsolationForest(

    n_estimators=150,

    contamination=0.02,

    random_state=42

)

model.fit(X)

# ------------------------------------------
# Prediction
# ------------------------------------------

prediction = model.predict(X)

df["Prediction"] = prediction

df["Risk"] = df["Prediction"].map({

    -1: "High Risk",

     1: "Low Risk"

})

df["Risk Score"] = model.decision_function(X)

# ------------------------------------------
# Save Model
# ------------------------------------------

os.makedirs("models", exist_ok=True)

joblib.dump(

    model,

    "models/prediction_model.pkl"

)

# ------------------------------------------
# Save Results
# ------------------------------------------

os.makedirs("results", exist_ok=True)

df.to_csv(

    "results/prediction_results.csv",

    index=False

)

# ------------------------------------------
# Summary
# ------------------------------------------

print()

print("=" * 60)

print("Prediction Model Created Successfully")

print("=" * 60)

print()

print("Low Risk :", (df["Risk"] == "Low Risk").sum())

print("High Risk :", (df["Risk"] == "High Risk").sum())

print()

print("Saved Model")

print("models/prediction_model.pkl")

print()

print("Saved Results")

print("results/prediction_results.csv")