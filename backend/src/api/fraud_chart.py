from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/charts/fraud-trend")
def fraud_trend():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT
                TO_CHAR(claim_date,'Mon') AS month,
                COUNT(*) AS fraud_claims

            FROM claims

            WHERE fraud_flag = TRUE

            GROUP BY
                EXTRACT(MONTH FROM claim_date),
                TO_CHAR(claim_date,'Mon')

            ORDER BY
                EXTRACT(MONTH FROM claim_date)

        """)).fetchall()

    return [
        {
            "month": row.month,
            "fraud": row.fraud_claims
        }
        for row in rows
    ]