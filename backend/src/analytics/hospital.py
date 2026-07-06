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

    h.hospital_id,

    h.hospital_name,

    h.hospital_type,

    h.city,

    h.state,

    COUNT(c.claim_id) AS total_claims,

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
        ) / COUNT(*),
    2) AS fraud_percentage

FROM claims c

JOIN hospitals h

ON c.hospital_id = h.hospital_id

GROUP BY

h.hospital_id,
h.hospital_name,
h.hospital_type,
h.city,
h.state

ORDER BY total_claim_amount DESC;

"""

df = pd.read_sql(
    text(query),
    engine
)

# -----------------------
# Hospital Risk Score
# -----------------------

max_avg = df["avg_claim"].max()

df["risk_score"] = (

    df["fraud_percentage"] * 0.7

    +

    (df["avg_claim"] / max_avg) * 30

)

df["risk_score"] = df["risk_score"].round(2)

# -----------------------
# Risk Category
# -----------------------

def risk(score):

    if score >= 70:
        return "High"

    elif score >= 40:
        return "Medium"

    else:
        return "Low"

df["risk_category"] = df["risk_score"].apply(risk)

print(df.head(20))

df.to_csv(
    "results/hospital_analytics.csv",
    index=False
)

print("\nSaved")
print("results/hospital_analytics.csv")