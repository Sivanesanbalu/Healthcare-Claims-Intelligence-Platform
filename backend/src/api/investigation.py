from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/investigation/{claim_id}")
def investigate_claim(claim_id: str):

    with engine.connect() as conn:

        row = conn.execute(
            text("""
                SELECT
                    c.claim_id,
                    c.claim_amount,
                    c.paid_amount,
                    c.fraud_flag,
                    c.fraud_type,

                    p.patient_name,

                    pr.provider_name,

                    h.hospital_name

                FROM claims c

                JOIN patients p
                    ON c.patient_id = p.patient_id

                JOIN providers pr
                    ON c.provider_id = pr.provider_id

                JOIN hospitals h
                    ON c.hospital_id = h.hospital_id

                WHERE c.claim_id = :id
            """),
            {"id": claim_id},
        ).fetchone()

    if row is None:
        return {
            "message": "Claim Not Found"
        }

    claim = dict(row._mapping)

    reasons = []

    risk_score = 0

    # High Claim Amount
    if claim["claim_amount"] >= 300000:
        reasons.append("High Claim Amount")
        risk_score += 30

    # Large Difference
    if (claim["claim_amount"] - claim["paid_amount"]) >= 100000:
        reasons.append("Large Payment Difference")
        risk_score += 25

    # Fraud Flag
    if claim["fraud_flag"]:
        reasons.append("Duplicate / Fraudulent Claim")
        risk_score += 35

    # Fraud Type
    if claim["fraud_type"] != "Normal":
        reasons.append(claim["fraud_type"])
        risk_score += 10

    # Final Risk Level
    if risk_score >= 70:
        risk_level = "High"
        recommendation = "Manual Investigation Required"

    elif risk_score >= 40:
        risk_level = "Medium"
        recommendation = "Review Before Approval"

    else:
        risk_level = "Low"
        recommendation = "Claim appears normal"

    return {

        "claim_id": claim["claim_id"],

        "patient_name": claim["patient_name"],

        "provider_name": claim["provider_name"],

        "hospital_name": claim["hospital_name"],

        "claim_amount": claim["claim_amount"],

        "paid_amount": claim["paid_amount"],

        "fraud_flag": claim["fraud_flag"],

        "fraud_type": claim["fraud_type"],

        "risk_score": risk_score,

        "risk_level": risk_level,

        "reasons": reasons,

        "recommendation": recommendation

    }