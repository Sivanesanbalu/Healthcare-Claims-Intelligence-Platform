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


def get_kpis():

    queries = {

        "Total Claims":
        """
        SELECT COUNT(*) FROM claims
        """,

        "Total Claim Amount":
        """
        SELECT SUM(claim_amount) FROM claims
        """,

        "Total Paid":
        """
        SELECT SUM(paid_amount) FROM claims
        """,

        "Fraud Claims":
        """
        SELECT COUNT(*)
        FROM claims
        WHERE fraud_flag=TRUE
        """,

        "Approved":
        """
        SELECT COUNT(*)
        FROM claims
        WHERE status='Approved'
        """,

        "Rejected":
        """
        SELECT COUNT(*)
        FROM claims
        WHERE status='Rejected'
        """,

        "Pending":
        """
        SELECT COUNT(*)
        FROM claims
        WHERE status='Pending'
        """

    }

    results = {}

    with engine.connect() as conn:

        for name, query in queries.items():

            value = conn.execute(
                text(query)
            ).scalar()

            results[name] = value

    return pd.DataFrame(
        results.items(),
        columns=["Metric","Value"]
    )


if __name__=="__main__":

    df = get_kpis()

    print(df)