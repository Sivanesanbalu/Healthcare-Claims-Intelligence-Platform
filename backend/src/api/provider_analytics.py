from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/provider/{provider_id}")
def provider_details(provider_id: str):

    with engine.connect() as conn:

        provider = conn.execute(
            text("""
                SELECT
                    provider_id,
                    provider_name,
                    specialization,
                    city,
                    state
                FROM providers
                WHERE provider_id = :id
            """),
            {"id": provider_id}
        ).fetchone()

        if provider is None:
            return {"message": "Provider Not Found"}

        analytics = conn.execute(
            text("""
                SELECT

                    COUNT(*) AS total_claims,

                    SUM(
                        CASE
                            WHEN status='Approved'
                            THEN 1
                            ELSE 0
                        END
                    ) AS approved,

                    SUM(
                        CASE
                            WHEN status='Pending'
                            THEN 1
                            ELSE 0
                        END
                    ) AS pending,

                    SUM(
                        CASE
                            WHEN status='Rejected'
                            THEN 1
                            ELSE 0
                        END
                    ) AS rejected,

                    SUM(
                        CASE
                            WHEN fraud_flag=true
                            THEN 1
                            ELSE 0
                        END
                    ) AS fraud_claims,

                    ROUND(AVG(claim_amount),2) AS average_claim

                FROM claims

                WHERE provider_id=:id
            """),
            {"id": provider_id}
        ).fetchone()

    provider = dict(provider._mapping)
    analytics = dict(analytics._mapping)

    total = analytics["total_claims"] or 0
    approved = analytics["approved"] or 0

    approval_rate = 0

    if total > 0:
        approval_rate = round((approved / total) * 100, 2)

    analytics["approval_rate"] = approval_rate

    return {

        "provider": provider,

        "analytics": analytics

    }