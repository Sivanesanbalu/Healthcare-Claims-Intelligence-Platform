import os
import sys
import pandas as pd
from sqlalchemy import text

# =====================================================
# Database Connection
# =====================================================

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
print("Healthcare Trend Analytics")
print("=" * 60)

# =====================================================
# Helper Function
# =====================================================

def execute_query(title, query, filename):

    print(f"\n{title}")

    df = pd.read_sql(
        text(query),
        engine
    )

    print(df.head())

    df.to_csv(
        f"results/{filename}",
        index=False
    )

    print(f"Saved : results/{filename}")

    return df


# =====================================================
# 1. Monthly Claims Trend
# =====================================================

execute_query(

    "Monthly Claims Trend",

    """

    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        COUNT(*) AS total_claims

    FROM claims

    GROUP BY month

    ORDER BY month;

    """,

    "monthly_claims.csv"

)

# =====================================================
# 2. Monthly Revenue Trend
# =====================================================

execute_query(

    "Monthly Revenue Trend",

    """

    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        ROUND(SUM(claim_amount),2) AS total_claim_amount

    FROM claims

    GROUP BY month

    ORDER BY month;

    """,

    "monthly_revenue.csv"

)

# =====================================================
# 3. Monthly Paid Trend
# =====================================================

execute_query(

    "Monthly Paid Trend",

    """

    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        ROUND(SUM(paid_amount),2) AS total_paid

    FROM claims

    GROUP BY month

    ORDER BY month;

    """,

    "monthly_paid.csv"

)

# =====================================================
# 4. Monthly Fraud Trend
# =====================================================

execute_query(

    "Monthly Fraud Trend",

    """

    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        COUNT(*) AS fraud_claims,

        ROUND(SUM(claim_amount),2) AS fraud_amount

    FROM claims

    WHERE fraud_flag = TRUE

    GROUP BY month

    ORDER BY month;

    """,

    "monthly_fraud.csv"

)

# =====================================================
# 5. Monthly Approval Trend
# =====================================================

execute_query(

    "Monthly Approval Trend",

    """

    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        COUNT(*) AS approved_claims

    FROM claims

    WHERE status='Approved'

    GROUP BY month

    ORDER BY month;

    """,

    "monthly_approved.csv"

)

# =====================================================
# 6. Monthly Rejection Trend
# =====================================================

execute_query(

    "Monthly Rejection Trend",

    """

    SELECT

        DATE_TRUNC('month', claim_date) AS month,

        COUNT(*) AS rejected_claims

    FROM claims

    WHERE status='Rejected'

    GROUP BY month

    ORDER BY month;

    """,

    "monthly_rejected.csv"

)

# =====================================================
# 7. Quarterly Analytics
# =====================================================

execute_query(

    "Quarterly Analytics",

    """

    SELECT

        DATE_TRUNC('quarter', claim_date) AS quarter,

        COUNT(*) AS total_claims,

        ROUND(SUM(claim_amount),2) AS revenue,

        ROUND(SUM(paid_amount),2) AS paid_amount

    FROM claims

    GROUP BY quarter

    ORDER BY quarter;

    """,

    "quarterly_analytics.csv"

)

# =====================================================
# 8. Yearly Analytics
# =====================================================

execute_query(

    "Yearly Analytics",

    """

    SELECT

        DATE_TRUNC('year', claim_date) AS year,

        COUNT(*) AS total_claims,

        ROUND(SUM(claim_amount),2) AS revenue,

        ROUND(SUM(paid_amount),2) AS paid_amount,

        SUM(
            CASE
                WHEN fraud_flag
                THEN 1
                ELSE 0
            END
        ) AS fraud_claims

    FROM claims

    GROUP BY year

    ORDER BY year;

    """,

    "yearly_analytics.csv"

)

print("\n" + "=" * 60)
print("Trend Analytics Completed Successfully!")
print("=" * 60)

print("\nGenerated Reports")

reports = [

    "monthly_claims.csv",
    "monthly_revenue.csv",
    "monthly_paid.csv",
    "monthly_fraud.csv",
    "monthly_approved.csv",
    "monthly_rejected.csv",
    "quarterly_analytics.csv",
    "yearly_analytics.csv"

]

for report in reports:

    print(f"✓ results/{report}")