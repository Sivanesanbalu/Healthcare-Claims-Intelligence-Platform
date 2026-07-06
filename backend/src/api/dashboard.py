from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/dashboard")
def dashboard():

    with engine.connect() as conn:

        total_claims = conn.execute(text("""
            SELECT COUNT(*) FROM claims
        """)).scalar()

        total_amount = conn.execute(text("""
            SELECT SUM(claim_amount) FROM claims
        """)).scalar()

        fraud_claims = conn.execute(text("""
            SELECT COUNT(*)
            FROM claims
            WHERE fraud_flag = TRUE
        """)).scalar()

        approved = conn.execute(text("""
            SELECT COUNT(*)
            FROM claims
            WHERE status='Approved'
        """)).scalar()

        approval_rate = round(
            approved * 100 / total_claims,
            2
        )

    return {
        "total_claims": total_claims,
        "revenue": float(total_amount),
        "fraud_claims": fraud_claims,
        "approval_rate": approval_rate
    }