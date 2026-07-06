import os
import sys
import pandas as pd
from sqlalchemy import text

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

query = """

SELECT

    p.patient_id,

    p.patient_name,

    p.age,

    p.gender,

    COUNT(c.claim_id) AS total_claims,

    COUNT(DISTINCT c.provider_id) AS providers_visited,

    COUNT(DISTINCT c.hospital_id) AS hospitals_visited,

    ROUND(SUM(c.claim_amount),2) AS total_claim_amount,

    ROUND(AVG(c.claim_amount),2) AS avg_claim,

    ROUND(AVG(c.paid_amount),2) AS avg_paid,

    SUM(
        CASE
            WHEN c.fraud_flag
            THEN 1
            ELSE 0
        END
    ) AS fraud_claims,

    ROUND(

        100.0 *

        SUM(
            CASE
                WHEN c.fraud_flag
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
p.gender

ORDER BY total_claim_amount DESC;

"""

df = pd.read_sql(
    text(query),
    engine
)

# ----------------------------------------
# Patient Risk Score
# ----------------------------------------

max_avg = df["avg_claim"].max()

df["risk_score"] = (

    df["fraud_percentage"] * 0.5

    +

    (df["providers_visited"] * 2)

    +

    (df["hospitals_visited"] * 2)

    +

    (df["avg_claim"] / max_avg) * 20

)

df["risk_score"] = df["risk_score"].round(2)

# ----------------------------------------
# Risk Category
# ----------------------------------------

def category(score):

    if score >= 70:
        return "High"

    elif score >= 40:
        return "Medium"

    return "Low"

df["risk_category"] = df["risk_score"].apply(category)

print(df.head(20))

os.makedirs("results", exist_ok=True)

df.to_csv(
    "results/patient_analytics.csv",
    index=False
)

print("\nSaved")
print("results/patient_analytics.csv")