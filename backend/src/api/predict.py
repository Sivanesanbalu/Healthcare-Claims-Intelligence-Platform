from fastapi import APIRouter
from pydantic import BaseModel
import joblib
import numpy as np
from pathlib import Path

router = APIRouter()

# Load Prediction Model
MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "prediction_model.pkl"

model = joblib.load(MODEL_PATH)


class ClaimInput(BaseModel):
    claim_amount: float
    paid_amount: float
    age: int
    length_of_stay: int


@router.post("/predict")
def predict(data: ClaimInput):

    features = np.array([[
        data.claim_amount,
        data.paid_amount,
        data.age,
        data.length_of_stay
    ]])

    prediction = model.predict(features)

    score = model.decision_function(features)

    risk_score = round((1 - score[0]) * 100, 2)

    risk_score = max(0, min(100, risk_score))

    if prediction[0] == -1:

        return {
            "prediction": "High Risk",
            "risk_score": risk_score
        }

    return {
        "prediction": "Low Risk",
        "risk_score": risk_score
    }