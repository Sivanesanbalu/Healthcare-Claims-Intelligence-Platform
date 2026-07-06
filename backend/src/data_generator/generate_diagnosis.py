import pandas as pd

diagnosis = [
    ("I10","Essential Hypertension"),
    ("E11","Type 2 Diabetes"),
    ("J18","Pneumonia"),
    ("N18","Chronic Kidney Disease"),
    ("C50","Breast Cancer"),
    ("M54","Back Pain"),
    ("K21","GERD"),
    ("J45","Asthma"),
    ("F32","Depression"),
    ("G40","Epilepsy"),
    ("A09","Gastroenteritis"),
    ("B20","HIV Disease"),
    ("I21","Acute Myocardial Infarction"),
    ("I50","Heart Failure"),
    ("J44","COPD"),
    ("E66","Obesity"),
    ("M17","Knee Osteoarthritis"),
    ("R51","Headache"),
    ("N39","Urinary Tract Infection"),
    ("Z00","General Health Examination")
]

df = pd.DataFrame(
    diagnosis,
    columns=["Diagnosis_Code","Diagnosis"]
)

df.to_csv("data/raw/diagnosis.csv", index=False)

print(df.head())