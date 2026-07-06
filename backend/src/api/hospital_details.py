from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()

@router.get("/hospital/{hospital_id}")
def get_hospital(hospital_id: str):

    with engine.connect() as conn:

        hospital = conn.execute(
            text("""
                SELECT
                    hospital_id,
                    hospital_name,
                    city,
                    state,
                    hospital_type
                FROM hospitals
                WHERE hospital_id=:id
            """),
            {"id": hospital_id}
        ).fetchone()

        if hospital is None:
            return {"message": "Hospital Not Found"}

        analytics = conn.execute(
            text("""
                SELECT

                    COUNT(*) total_claims,

                    SUM(
                        CASE
                            WHEN status='Approved'
                            THEN 1
                            ELSE 0
                        END
                    ) approved,

                    SUM(
                        CASE
                            WHEN status='Pending'
                            THEN 1
                            ELSE 0
                        END
                    ) pending,

                    SUM(
                        CASE
                            WHEN status='Rejected'
                            THEN 1
                            ELSE 0
                        END
                    ) rejected,

                    SUM(
                        CASE
                            WHEN fraud_flag=true
                            THEN 1
                            ELSE 0
                        END
                    ) fraud_claims,

                    ROUND(AVG(claim_amount),2) average_claim

                FROM claims

                WHERE hospital_id=:id

            """),
            {"id": hospital_id}
        ).fetchone()

    analytics = dict(analytics._mapping)

    if analytics["total_claims"] > 0:
        analytics["approval_rate"] = round(
            analytics["approved"] * 100 / analytics["total_claims"],
            2
        )
    else:
        analytics["approval_rate"] = 0

    return {
        "hospital": dict(hospital._mapping),
        "analytics": analytics,
    }