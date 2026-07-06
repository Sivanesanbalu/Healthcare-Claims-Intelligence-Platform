from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/providers")
def get_providers():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                p.provider_id,

                p.provider_name,

                p.specialization,

                COUNT(c.claim_id) AS total_claims,

                ROUND(SUM(c.claim_amount),2) AS total_claim_amount,

                ROUND(
                    AVG(c.claim_amount),
                    2
                ) AS avg_claim,

                SUM(
                    CASE
                        WHEN c.fraud_flag
                        THEN 1
                        ELSE 0
                    END
                ) AS fraud_claims,

                ROUND(
                    100.0 *
                    SUM(
                        CASE
                            WHEN c.fraud_flag
                            THEN 1
                            ELSE 0
                        END
                    ) / COUNT(*),
                2) AS fraud_percentage

            FROM claims c

            JOIN providers p
            ON c.provider_id = p.provider_id

            GROUP BY

                p.provider_id,
                p.provider_name,
                p.specialization

            ORDER BY total_claim_amount DESC

        """))

        providers = []

        for row in rows:

            fraud = float(row.fraud_percentage)

            if fraud >= 15:
                risk = "High"
            elif fraud >= 7:
                risk = "Medium"
            else:
                risk = "Low"

            providers.append({

                "provider_id": row.provider_id,

                "provider_name": row.provider_name,

                "specialization": row.specialization,

                "total_claims": row.total_claims,

                "total_claim_amount": float(row.total_claim_amount),

                "avg_claim": float(row.avg_claim),

                "fraud_percentage": fraud,

                "risk_category": risk

            })

    return providers