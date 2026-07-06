from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


# ------------------------------------
# Claims Status
# ------------------------------------
@router.get("/claim-status")
def claim_status():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                status,

                COUNT(*) AS total

            FROM claims

            GROUP BY status

            ORDER BY total DESC

        """))

        data = []

        for row in rows:
            data.append({
                "status": row.status,
                "total": row.total
            })

    return data


# ------------------------------------
# Diagnosis
# ------------------------------------
@router.get("/diagnosis")
def diagnosis():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                d.diagnosis,

                COUNT(*) AS total

            FROM claims c

            JOIN diagnosis d

            ON c.diagnosis_code=d.diagnosis_code

            GROUP BY d.diagnosis

            ORDER BY total DESC

            LIMIT 10

        """))

        data = []

        for row in rows:

            data.append({

                "diagnosis": row.diagnosis,

                "total": row.total

            })

    return data


# ------------------------------------
# State
# ------------------------------------
@router.get("/state-claims")
def state_claims():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                state,

                COUNT(*) AS total

            FROM patients p

            JOIN claims c

            ON p.patient_id=c.patient_id

            GROUP BY state

            ORDER BY total DESC

        """))

        data = []

        for row in rows:

            data.append({

                "state": row.state,

                "total": row.total

            })

    return data


# ------------------------------------
# Monthly Claims
# ------------------------------------
@router.get("/monthly-claims")
def monthly_claims():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                TO_CHAR(claim_date,'Mon') AS month,

                COUNT(*) AS total

            FROM claims

            GROUP BY

                TO_CHAR(claim_date,'Mon'),

                EXTRACT(MONTH FROM claim_date)

            ORDER BY

                EXTRACT(MONTH FROM claim_date)

        """))

        data = []

        for row in rows:

            data.append({

                "month": row.month,

                "claims": row.total

            })

    return data


# ------------------------------------
# Fraud Type
# ------------------------------------
@router.get("/fraud-types")
def fraud_types():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                fraud_type,

                COUNT(*) AS total

            FROM claims

            WHERE fraud_flag=TRUE

            GROUP BY fraud_type

            ORDER BY total DESC

        """))

        data = []

        for row in rows:

            data.append({

                "fraud_type": row.fraud_type,

                "total": row.total

            })

    return data