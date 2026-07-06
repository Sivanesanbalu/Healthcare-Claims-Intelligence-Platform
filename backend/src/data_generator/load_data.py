import pandas as pd


class DataLoader:

    def __init__(self):

        # Patients
        self.patients = pd.read_csv(
            "data/raw/patients.csv",
            dtype={
                "Patient_ID": str
            }
        )

        # Providers
        self.providers = pd.read_csv(
            "data/raw/providers.csv",
            dtype={
                "Provider_ID": str
            }
        )

        # Hospitals
        self.hospitals = pd.read_csv(
            "data/raw/hospitals.csv",
            dtype={
                "Hospital_ID": str
            }
        )

        # Insurance
        self.insurance = pd.read_csv(
            "data/raw/insurance.csv",
            dtype={
                "Insurance_ID": str
            }
        )

        # Diagnosis Codes
        self.diagnosis = pd.read_csv(
            "data/raw/diagnosis.csv",
            dtype={
                "Diagnosis_Code": str
            }
        )

        # Procedure Codes
        self.procedures = pd.read_csv(
            "data/raw/procedures.csv",
            dtype={
                "Procedure_Code": str
            }
        )