import random


class BusinessRules:

    # Claim Status
    STATUS = [
        "Approved",
        "Rejected",
        "Pending"
    ]

    # Claim Type
    CLAIM_TYPE = [
        "Cashless",
        "Reimbursement"
    ]

    # Procedure Cost Range (INR)
    PROCEDURE_COST = {

        "99213": (500, 2000),          # Office Visit
        "93000": (1000, 3000),         # Electrocardiogram
        "80053": (800, 2500),          # Comprehensive Metabolic Panel
        "71045": (1500, 5000),         # Chest X-Ray
        "70450": (5000, 15000),        # CT Brain
        "74177": (7000, 18000),        # CT Abdomen
        "45378": (6000, 12000),        # Colonoscopy
        "43239": (5000, 10000),        # Upper GI Endoscopy
        "66984": (30000, 60000),       # Cataract Surgery
        "27447": (180000, 350000),     # Knee Replacement
        "33533": (250000, 600000),     # CABG Surgery
        "47562": (40000, 80000),       # Gallbladder Removal
        "27130": (150000, 300000),     # Hip Replacement
        "29881": (35000, 70000),       # Knee Arthroscopy
        "12001": (1000, 5000),         # Wound Repair
        "81002": (300, 800),           # Urine Analysis
        "85025": (400, 1200),          # Complete Blood Count
        "36415": (100, 300),           # Blood Collection
        "90471": (500, 1500),          # Vaccination Administration
        "90686": (800, 2000)           # Influenza Vaccine
    }

    @staticmethod
    def generate_amount(code):
        """
        Generate a realistic claim amount based on procedure code.
        """

        # Convert any numeric value to string
        code = str(code).strip()

        # Check whether the procedure exists
        if code not in BusinessRules.PROCEDURE_COST:
            raise ValueError(
                f"Unknown Procedure Code: {code}"
            )

        low, high = BusinessRules.PROCEDURE_COST[code]

        return random.randint(low, high)

    @staticmethod
    def generate_paid_amount(claim_amount):
        """
        Insurance usually pays between 70% and 100% of the claim.
        """

        return int(
            claim_amount * random.uniform(0.70, 1.00)
        )

    @staticmethod
    def generate_status():
        """
        Random claim status.
        """

        return random.choice(
            BusinessRules.STATUS
        )

    @staticmethod
    def generate_claim_type():
        """
        Cashless or Reimbursement.
        """

        return random.choice(
            BusinessRules.CLAIM_TYPE
        )