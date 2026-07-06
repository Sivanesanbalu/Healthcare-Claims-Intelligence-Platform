import os
import sys
import pandas as pd
from sqlalchemy import text

# ----------------------------------------
# Database Connection
# ----------------------------------------

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "database"
        )
    )
)

from db_config import engine

os.makedirs("results", exist_ok=True)

print("=" * 60)
print("Healthcare Fraud Analytics")
print("=" * 60)

# ===========================================================
# 1. Fraud Summary
# ===========================================================

summary_query = """

SELECT

COUNT(*) AS total_claims,

SUM(CASE WHEN fraud_flag THEN 1 ELSE 0 END) AS fraud_claims,

ROUND(
100.0 *
SUM(CASE WHEN fraud_flag THEN 1 ELSE 0 END)
/ COUNT(*),
2
) AS fraud_percentage,

ROUND(
SUM(
CASE
WHEN fraud_flag
THEN claim_amount
ELSE 0
END
),2) AS fraud_amount

FROM claims;

"""

summary = pd.read_sql(text(summary_query), engine)

print("\nFraud Summary")
print(summary)

summary.to_csv(
    "results/fraud_summary.csv",
    index=False
)

# ===========================================================
# 2. Fraud By Type
# ===========================================================

fraud_type_query = """

SELECT

fraud_type,

COUNT(*) AS fraud_claims,

ROUND(SUM(claim_amount),2) AS fraud_amount

FROM claims

WHERE fraud_flag = TRUE

GROUP BY fraud_type

ORDER BY fraud_claims DESC;

"""

fraud_type = pd.read_sql(
    text(fraud_type_query),
    engine
)

print("\nFraud By Type")
print(fraud_type)

fraud_type.to_csv(
    "results/fraud_by_type.csv",
    index=False
)

# ===========================================================
# 3. Top Fraud Providers
# ===========================================================

provider_query = """

SELECT

p.provider_name,

COUNT(*) AS fraud_claims,

ROUND(SUM(c.claim_amount),2) AS fraud_amount

FROM claims c

JOIN providers p

ON c.provider_id=p.provider_id

WHERE c.fraud_flag=TRUE

GROUP BY p.provider_name

ORDER BY fraud_claims DESC

LIMIT 20;

"""

provider = pd.read_sql(
    text(provider_query),
    engine
)

print("\nTop Fraud Providers")
print(provider)

provider.to_csv(
    "results/top_fraud_providers.csv",
    index=False
)

# ===========================================================
# 4. Top Fraud Hospitals
# ===========================================================

hospital_query = """

SELECT

h.hospital_name,

COUNT(*) AS fraud_claims,

ROUND(SUM(c.claim_amount),2) AS fraud_amount

FROM claims c

JOIN hospitals h

ON c.hospital_id=h.hospital_id

WHERE c.fraud_flag=TRUE

GROUP BY h.hospital_name

ORDER BY fraud_claims DESC

LIMIT 20;

"""

hospital = pd.read_sql(
    text(hospital_query),
    engine
)

print("\nTop Fraud Hospitals")
print(hospital)

hospital.to_csv(
    "results/top_fraud_hospitals.csv",
    index=False
)

# ===========================================================
# 5. Top Fraud Patients
# ===========================================================

patient_query = """

SELECT

p.patient_name,

COUNT(*) AS fraud_claims,

ROUND(SUM(c.claim_amount),2) AS fraud_amount

FROM claims c

JOIN patients p

ON c.patient_id=p.patient_id

WHERE c.fraud_flag=TRUE

GROUP BY p.patient_name

ORDER BY fraud_claims DESC

LIMIT 20;

"""

patient = pd.read_sql(
    text(patient_query),
    engine
)

print("\nTop Fraud Patients")
print(patient)

patient.to_csv(
    "results/top_fraud_patients.csv",
    index=False
)

# ===========================================================
# 6. Monthly Fraud Trend
# ===========================================================

trend_query = """

SELECT

DATE_TRUNC('month',claim_date) AS month,

COUNT(*) AS fraud_claims,

ROUND(SUM(claim_amount),2) AS fraud_amount

FROM claims

WHERE fraud_flag=TRUE

GROUP BY month

ORDER BY month;

"""

trend = pd.read_sql(
    text(trend_query),
    engine
)

print("\nMonthly Fraud Trend")
print(trend)

trend.to_csv(
    "results/monthly_fraud_trend.csv",
    index=False
)

# ===========================================================
# 7. Fraud by Insurance Company
# ===========================================================

insurance_query = """

SELECT

i.insurance_company,

COUNT(*) AS fraud_claims,

ROUND(SUM(c.claim_amount),2) AS fraud_amount

FROM claims c

JOIN insurance i

ON c.insurance_id=i.insurance_id

WHERE c.fraud_flag=TRUE

GROUP BY i.insurance_company

ORDER BY fraud_claims DESC;

"""

insurance = pd.read_sql(
    text(insurance_query),
    engine
)

print("\nFraud by Insurance Company")
print(insurance)

insurance.to_csv(
    "results/fraud_by_insurance.csv",
    index=False
)

print("\n" + "=" * 60)
print("Fraud Analytics Completed Successfully!")
print("=" * 60)

print("\nGenerated Reports:")

files = [
    "fraud_summary.csv",
    "fraud_by_type.csv",
    "top_fraud_providers.csv",
    "top_fraud_hospitals.csv",
    "top_fraud_patients.csv",
    "monthly_fraud_trend.csv",
    "fraud_by_insurance.csv"
]

for file in files:
    print(f"✓ results/{file}")