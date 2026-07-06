from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/fraud")
def get_fraud():

    with engine.connect() as conn:

        rows = conn.execute(text("""

        SELECT

            c.claim_id,

            p.patient_name,

            pr.provider_name,

            h.hospital_name,

            d.diagnosis,

            c.claim_amount,

            c.paid_amount,

            c.claim_date,

            c.status,

            c.fraud_flag,

            c.fraud_type

        FROM claims c

        JOIN patients p
            ON c.patient_id = p.patient_id

        JOIN providers pr
            ON c.provider_id = pr.provider_id

        JOIN hospitals h
            ON c.hospital_id = h.hospital_id

        JOIN diagnosis d
            ON c.diagnosis_code = d.diagnosis_code

        WHERE c.fraud_flag = TRUE

        ORDER BY

            c.claim_amount DESC

        LIMIT 500

        """))

        fraud = []

        for row in rows:

            amount = float(row.claim_amount)

            if amount >= 300000:
                risk = "High"

            elif amount >= 100000:
                risk = "Medium"

            else:
                risk = "Low"

            fraud.append({

                "claim_id": row.claim_id,

                "patient_name": row.patient_name,

                "provider_name": row.provider_name,

                "hospital_name": row.hospital_name,

                "diagnosis": row.diagnosis,

                "claim_amount": amount,

                "paid_amount": float(row.paid_amount),

                "claim_date": str(row.claim_date),

                "status": row.status,

                "fraud_type": row.fraud_type,

                "risk_category": risk

            })

    return fraud