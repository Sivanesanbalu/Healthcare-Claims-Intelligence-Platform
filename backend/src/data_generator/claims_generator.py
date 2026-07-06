import random
from datetime import datetime, timedelta

from load_data import DataLoader
from business_rules import BusinessRules


class ClaimGenerator:

    def __init__(self):
        self.data = DataLoader()

    def random_date(self):
        """
        Generate a random claim date between 2022 and 2025.
        """
        start_date = datetime(2022, 1, 1)
        end_date = datetime(2025, 12, 31)

        days = (end_date - start_date).days

        return (
            start_date + timedelta(days=random.randint(0, days))
        ).strftime("%Y-%m-%d")

    def generate_claim(self, claim_number):

        patient = self.data.patients.sample(n=1).iloc[0]

        provider = self.data.providers.sample(n=1).iloc[0]

        hospital = self.data.hospitals.sample(n=1).iloc[0]

        insurance = self.data.insurance.sample(n=1).iloc[0]

        diagnosis = self.data.diagnosis.sample(n=1).iloc[0]

        procedure = self.data.procedures.sample(n=1).iloc[0]

        procedure_code = str(procedure["Procedure_Code"]).strip()

        claim_amount = BusinessRules.generate_amount(
            procedure_code
        )

        paid_amount = BusinessRules.generate_paid_amount(
            claim_amount
        )

        return {

            "Claim_ID": f"CLM{claim_number:08}",

            "Patient_ID": patient["Patient_ID"],

            "Provider_ID": provider["Provider_ID"],

            "Hospital_ID": hospital["Hospital_ID"],

            "Insurance_ID": insurance["Insurance_ID"],

            "Diagnosis_Code": diagnosis["Diagnosis_Code"],

            "Procedure_Code": procedure_code,

            "Claim_Amount": claim_amount,

            "Paid_Amount": paid_amount,

            "Claim_Date": self.random_date(),

            "Status": BusinessRules.generate_status(),

            "Claim_Type": BusinessRules.generate_claim_type()
        }