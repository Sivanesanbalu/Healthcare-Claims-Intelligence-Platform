import os
import sys

from sqlalchemy import text

# --------------------------------------------------
# Import Database Engine
# --------------------------------------------------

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


# --------------------------------------------------
# Common Function
# --------------------------------------------------

def run_query(title, query):

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    with engine.connect() as conn:

        result = conn.execute(text(query))

        rows = result.fetchall()

        if len(rows) == 0:
            print("No Records Found")
            return

        for row in rows:
            print(row)


# ==================================================
# 1. Total Claims
# ==================================================

run_query(
    "Total Claims",
    """
    SELECT COUNT(*) AS total_claims
    FROM claims;
    """
)

# ==================================================
# 2. Total Claim Amount
# ==================================================

run_query(
    "Total Claim Amount",
    """
    SELECT ROUND(SUM(claim_amount),2)
    FROM claims;
    """
)

# ==================================================
# 3. Total Paid Amount
# ==================================================

run_query(
    "Total Paid Amount",
    """
    SELECT ROUND(SUM(paid_amount),2)
    FROM claims;
    """
)

# ==================================================
# 4. Fraud Claims
# ==================================================

run_query(
    "Fraud Claims",
    """
    SELECT COUNT(*)
    FROM claims
    WHERE fraud_flag = TRUE;
    """
)

# ==================================================
# 5. Fraud Percentage
# ==================================================

run_query(
    "Fraud Percentage",
    """
    SELECT ROUND(
        (
            SUM(
                CASE
                    WHEN fraud_flag THEN 1
                    ELSE 0
                END
            ) * 100.0
        ) / COUNT(*),
    2)
    FROM claims;
    """
)

# ==================================================
# 6. Status Distribution
# ==================================================

run_query(
    "Claim Status Distribution",
    """
    SELECT

        status,

        COUNT(*) AS total_claims

    FROM claims

    GROUP BY status

    ORDER BY total_claims DESC;
    """
)

# ==================================================
# 7. Claim Type Distribution
# ==================================================

run_query(
    "Claim Type Distribution",
    """
    SELECT

        claim_type,

        COUNT(*) AS total_claims

    FROM claims

    GROUP BY claim_type

    ORDER BY total_claims DESC;
    """
)

# ==================================================
# 8. Top 10 Providers
# ==================================================

run_query(
    "Top 10 Providers",
    """
    SELECT

        provider_id,

        COUNT(*) AS total_claims,

        ROUND(SUM(claim_amount),2) AS total_amount

    FROM claims

    GROUP BY provider_id

    ORDER BY total_amount DESC

    LIMIT 10;
    """
)

# ==================================================
# 9. Top 10 Hospitals
# ==================================================

run_query(
    "Top 10 Hospitals",
    """
    SELECT

        hospital_id,

        COUNT(*) AS total_claims,

        ROUND(SUM(claim_amount),2) AS total_amount

    FROM claims

    GROUP BY hospital_id

    ORDER BY total_amount DESC

    LIMIT 10;
    """
)

# ==================================================
# 10. Monthly Claims Trend
# ==================================================

run_query(
    "Monthly Claims Trend",
    """
    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        COUNT(*) AS total_claims,

        ROUND(SUM(claim_amount),2) AS total_amount

    FROM claims

    GROUP BY month

    ORDER BY month;
    """
)

print("\n" + "=" * 60)
print("SQL Analytics Completed Successfully!")
print("=" * 60)