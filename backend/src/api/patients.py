from fastapi import APIRouter
from sqlalchemy import text
from src.database.db_config import engine

router = APIRouter()


# ===============================
# Get All Patients
# ===============================

@router.get("/patients")
def get_patients():

    with engine.connect() as conn:

        rows = conn.execute(text("""

            SELECT

                p.patient_id,
                p.patient_name,
                p.age,
                p.gender,
                p.state,

                COUNT(c.claim_id) AS total_claims,

                COUNT(DISTINCT c.provider_id) AS providers_visited,

                COUNT(DISTINCT c.hospital_id) AS hospitals_visited,

                ROUND(
                    SUM(c.claim_amount),
                    2
                ) AS total_claim_amount,

                ROUND(
                    AVG(c.claim_amount),
                    2
                ) AS avg_claim,

                ROUND(
                    AVG(c.paid_amount),
                    2
                ) AS avg_paid,

                SUM(
                    CASE
                        WHEN c.fraud_flag = TRUE
                        THEN 1
                        ELSE 0
                    END
                ) AS fraud_claims,

                ROUND(

                    100.0 *

                    SUM(
                        CASE
                            WHEN c.fraud_flag = TRUE
                            THEN 1
                            ELSE 0
                        END
                    )

                    / COUNT(*),

                2) AS fraud_percentage

            FROM claims c

            JOIN patients p
            ON c.patient_id = p.patient_id

            GROUP BY

                p.patient_id,
                p.patient_name,
                p.age,
                p.gender,
                p.state

            ORDER BY
                total_claim_amount DESC

        """))

        patients = []

        for row in rows:

            fraud = float(row.fraud_percentage)

            if fraud >= 15:
                risk = "High"
            elif fraud >= 7:
                risk = "Medium"
            else:
                risk = "Low"

            patients.append({

                "patient_id": row.patient_id,
                "patient_name": row.patient_name,
                "age": row.age,
                "gender": row.gender,
                "state": row.state,

                "providers_visited": row.providers_visited,
                "hospitals_visited": row.hospitals_visited,

                "total_claims": row.total_claims,

                "total_claim_amount": float(row.total_claim_amount),

                "avg_claim": float(row.avg_claim),

                "avg_paid": float(row.avg_paid),

                "fraud_claims": row.fraud_claims,

                "fraud_percentage": fraud,

                "risk_category": risk

            })

    return patients


# ===============================
# Get Single Patient Analytics
# ===============================

@router.get("/patient/{patient_id}")
def get_patient(patient_id: str):

    with engine.connect() as conn:

        patient = conn.execute(
            text("""

                SELECT

                    patient_id,
                    patient_name,
                    age,
                    gender,
                    state

                FROM patients

                WHERE patient_id = :id

            """),
            {"id": patient_id}
        ).fetchone()

        if patient is None:
            return {
                "message": "Patient Not Found"
            }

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
                            WHEN fraud_flag=TRUE
                            THEN 1
                            ELSE 0
                        END
                    ) AS fraud_claims,

                    ROUND(
                        AVG(claim_amount),
                        2
                    ) AS average_claim,

                    ROUND(
                        SUM(claim_amount),
                        2
                    ) AS total_claim_amount

                FROM claims

                WHERE patient_id = :id

            """),
            {"id": patient_id}
        ).fetchone()

    analytics = dict(analytics._mapping)

    if analytics["total_claims"] > 0:

        analytics["approval_rate"] = round(

            analytics["approved"]
            * 100
            / analytics["total_claims"],

            2

        )

    else:

        analytics["approval_rate"] = 0

    return {

        "patient": dict(patient._mapping),

        "analytics": analytics

    }