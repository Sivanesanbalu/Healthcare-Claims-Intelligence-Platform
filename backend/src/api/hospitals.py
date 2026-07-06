from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/hospitals")
def get_hospitals():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                h.hospital_id,
                h.hospital_name,
                h.hospital_type,
                h.city,
                h.state,

                COUNT(c.claim_id) AS total_claims,

                ROUND(
                    SUM(c.claim_amount),
                    2
                ) AS total_claim_amount,

                ROUND(
                    AVG(c.claim_amount),
                    2
                ) AS avg_claim,

                ROUND(
                    AVG(c.paid_amount),
                    2
                ) AS avg_paid,

                SUM(
                    CASE
                        WHEN c.fraud_flag = TRUE
                        THEN 1
                        ELSE 0
                    END
                ) AS fraud_claims,

                ROUND(
                    100.0 *
                    SUM(
                        CASE
                            WHEN c.fraud_flag = TRUE
                            THEN 1
                            ELSE 0
                        END
                    ) / COUNT(*),
                2) AS fraud_percentage

            FROM claims c

            JOIN hospitals h
            ON c.hospital_id = h.hospital_id

            GROUP BY

                h.hospital_id,
                h.hospital_name,
                h.hospital_type,
                h.city,
                h.state

            ORDER BY
                total_claim_amount DESC

        """))

        hospitals = []

        for row in rows:

            fraud = float(row.fraud_percentage)

            if fraud >= 15:
                risk = "High"
            elif fraud >= 7:
                risk = "Medium"
            else:
                risk = "Low"

            hospitals.append({

                "hospital_id": row.hospital_id,
                "hospital_name": row.hospital_name,
                "hospital_type": row.hospital_type,
                "city": row.city,
                "state": row.state,

                "total_claims": row.total_claims,

                "total_claim_amount": float(row.total_claim_amount),

                "avg_claim": float(row.avg_claim),

                "avg_paid": float(row.avg_paid),

                "fraud_claims": row.fraud_claims,

                "fraud_percentage": fraud,

                "risk_category": risk

            })

    return hospitals