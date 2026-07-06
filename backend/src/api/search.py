from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


@router.get("/search")
def search(q: str):

    keyword = f"%{q}%"

    with engine.connect() as conn:

        rows = conn.execute(
            text("""

            SELECT

                c.claim_id,

                p.patient_name,

                pr.provider_name,

                h.hospital_name,

                c.status,

                c.claim_amount,

                c.fraud_flag

            FROM claims c

            JOIN patients p
            ON c.patient_id = p.patient_id

            JOIN providers pr
            ON c.provider_id = pr.provider_id

            JOIN hospitals h
            ON c.hospital_id = h.hospital_id

            WHERE

                c.claim_id ILIKE :keyword

                OR p.patient_name ILIKE :keyword

                OR pr.provider_name ILIKE :keyword

                OR h.hospital_name ILIKE :keyword

            ORDER BY c.claim_date DESC

            LIMIT 20

            """),
            {
                "keyword": keyword
            }
        )

        data = []

        for row in rows:

            data.append({

                "claim_id": row.claim_id,

                "patient_name": row.patient_name,

                "provider_name": row.provider_name,

                "hospital_name": row.hospital_name,

                "claim_amount": float(row.claim_amount),

                "status": row.status,

                "fraud": row.fraud_flag

            })

    return data