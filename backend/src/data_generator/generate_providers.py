from faker import Faker
import pandas as pd
import random

fake = Faker("en_IN")

NUM_PROVIDERS = 2000

specializations = [
    "Cardiology",
    "Orthopedics",
    "Neurology",
    "Dermatology",
    "General Medicine",
    "Pediatrics",
    "Oncology",
    "Gynecology",
    "ENT",
    "Psychiatry",
    "Ophthalmology",
    "Urology"
]

providers = []

for i in range(1, NUM_PROVIDERS + 1):

    provider = {
        "Provider_ID": f"PR{i:05}",
        "Provider_Name": fake.name(),
        "Specialization": random.choice(specializations),
        "Experience_Years": random.randint(1, 35),
        "City": fake.city(),
        "State": fake.state(),
        "License_Number": f"LIC{random.randint(100000,999999)}"
    }

    providers.append(provider)

df = pd.DataFrame(providers)

df.to_csv("data/raw/providers.csv", index=False)

print(df.head())
print(f"\nTotal Providers : {len(df)}")