from faker import Faker
import pandas as pd
import random

fake = Faker()

NUM_PATIENTS = 10000

patients = []

genders = ["Male", "Female"]

states = [
    "Tamil Nadu",
    "Kerala",
    "Karnataka",
    "Andhra Pradesh",
    "Telangana"
]

for i in range(1, NUM_PATIENTS + 1):

    patient = {
        "Patient_ID": f"P{i:06}",
        "Patient_Name": fake.name(),
        "Age": random.randint(18, 90),
        "Gender": random.choice(genders),
        "State": random.choice(states),
        "Phone": fake.phone_number(),
        "Email": fake.email()
    }

    patients.append(patient)

df = pd.DataFrame(patients)

df.to_csv(
    "data/raw/patients.csv",
    index=False
)

print(df.head())

print("\nPatients Generated Successfully!")

print(f"Total Patients : {len(df)}")