import pandas as pd

insurance_companies = [
    "Star Health",
    "Niva Bupa",
    "ICICI Lombard",
    "HDFC ERGO",
    "Care Health",
    "Aditya Birla Health",
    "Bajaj Allianz",
    "Reliance General",
    "SBI General",
    "Tata AIG",
    "ACKO",
    "Future Generali",
    "Universal Sompo",
    "Go Digit",
    "Chola MS",
    "Oriental Insurance",
    "New India Assurance",
    "United India Insurance",
    "National Insurance",
    "ManipalCigna"
]

records = []

for i, company in enumerate(insurance_companies, start=1):
    records.append({
        "Insurance_ID": f"INS{i:03}",
        "Insurance_Company": company
    })

df = pd.DataFrame(records)

df.to_csv("data/raw/insurance.csv", index=False)

print(df)
print(f"\nInsurance Companies: {len(df)}")