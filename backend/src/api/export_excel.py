from fastapi import APIRouter
from fastapi.responses import FileResponse
from sqlalchemy import text
from src.database.db_config import engine

from openpyxl import Workbook

import os

router = APIRouter()


@router.get("/claim/{claim_id}/excel")
def export_excel(claim_id: str):

    with engine.connect() as conn:

        row = conn.execute(
            text("""

            SELECT

                c.claim_id,
                c.claim_amount,
                c.paid_amount,
                c.claim_date,
                c.status,
                c.claim_type,
                c.fraud_flag,
                c.fraud_type,

                p.patient_name,
                p.age,
                p.gender,
                p.state,

                pr.provider_name,
                pr.specialization,

                h.hospital_name,
                h.city,
                h.state AS hospital_state,
                h.hospital_type,

                i.insurance_company,

                d.diagnosis,

                pc.procedure_name

            FROM claims c

            JOIN patients p
            ON c.patient_id = p.patient_id

            JOIN providers pr
            ON c.provider_id = pr.provider_id

            JOIN hospitals h
            ON c.hospital_id = h.hospital_id

            JOIN insurance i
            ON c.insurance_id = i.insurance_id

            JOIN diagnosis d
            ON c.diagnosis_code = d.diagnosis_code

            JOIN procedures pc
            ON c.procedure_code = pc.procedure_code

            WHERE c.claim_id = :id

            """),
            {"id": claim_id}

        ).fetchone()

    if row is None:
        return {"message": "Claim Not Found"}

    claim = dict(row._mapping)

    os.makedirs("reports", exist_ok=True)

    filename = f"reports/{claim_id}.xlsx"

    wb = Workbook()

    ws = wb.active

    ws.title = "Claim Report"

    ws.append(["Field", "Value"])

    for key, value in claim.items():

        ws.append([key, str(value)])

    wb.save(filename)

    return FileResponse(
        filename,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename=f"{claim_id}.xlsx"
    )