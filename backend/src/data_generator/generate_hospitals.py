from faker import Faker
import pandas as pd
import random

fake = Faker("en_IN")

hospital_names = [
    "Apollo Hospitals",
    "Fortis Hospital",
    "AIIMS",
    "Manipal Hospital",
    "Kauvery Hospital",
    "Global Hospital",
    "Medanta",
    "Narayana Health",
    "Aster Medcity",
    "SRM Medical College Hospital",
    "MIOT International",
    "Yashoda Hospital",
    "Ruby Hall Clinic",
    "CMC Vellore",
    "Sri Ramachandra Hospital"
]

hospital_types = [
    "Government",
    "Private",
    "Teaching",
    "Multi Specialty"
]

records = []

NUM_HOSPITALS = 300

for i in range(1, NUM_HOSPITALS + 1):

    records.append({
        "Hospital_ID": f"H{i:04}",
        "Hospital_Name": random.choice(hospital_names),
        "Hospital_Type": random.choice(hospital_types),
        "City": fake.city(),
        "State": fake.state(),
        "Beds": random.randint(50, 1500)
    })

df = pd.DataFrame(records)

df.to_csv("data/raw/hospitals.csv", index=False)

print(df.head())
print(f"\nHospitals Generated : {len(df)}")