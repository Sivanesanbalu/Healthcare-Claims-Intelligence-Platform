from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/charts/claim-status")
def claim_status():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT
                status,
                COUNT(*) AS total

            FROM claims

            GROUP BY status

            ORDER BY status

        """)).fetchall()

    return [
        {
            "name": row.status,
            "value": row.total
        }
        for row in rows
    ]