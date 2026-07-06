from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/charts/monthly-revenue")
def monthly_revenue():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT
                TO_CHAR(claim_date,'Mon') AS month,
                SUM(paid_amount) AS revenue

            FROM claims

            GROUP BY
                EXTRACT(MONTH FROM claim_date),
                TO_CHAR(claim_date,'Mon')

            ORDER BY
                EXTRACT(MONTH FROM claim_date)

        """)).fetchall()

    return [
        {
            "month": r.month,
            "revenue": float(r.revenue)
        }
        for r in rows
    ]