from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/dashboard-summary")
def dashboard_summary():

    with engine.connect() as conn:

        total_claims = conn.execute(
            text("SELECT COUNT(*) FROM claims")
        ).scalar()

        approved = conn.execute(
            text("SELECT COUNT(*) FROM claims WHERE status='Approved'")
        ).scalar()

        pending = conn.execute(
            text("SELECT COUNT(*) FROM claims WHERE status='Pending'")
        ).scalar()

        rejected = conn.execute(
            text("SELECT COUNT(*) FROM claims WHERE status='Rejected'")
        ).scalar()

        fraud_claims = conn.execute(
            text("SELECT COUNT(*) FROM claims WHERE fraud_flag=true")
        ).scalar()

    return {
        "total_claims": total_claims,
        "approved": approved,
        "pending": pending,
        "rejected": rejected,
        "fraud_claims": fraud_claims,
        "high_risk": 2000
    }