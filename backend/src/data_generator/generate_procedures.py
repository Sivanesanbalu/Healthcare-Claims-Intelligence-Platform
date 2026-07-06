import pandas as pd

procedures = [
    ("99213","Office Visit"),
    ("93000","Electrocardiogram"),
    ("80053","Comprehensive Metabolic Panel"),
    ("71045","Chest X-Ray"),
    ("70450","CT Brain"),
    ("74177","CT Abdomen"),
    ("45378","Colonoscopy"),
    ("43239","Upper GI Endoscopy"),
    ("66984","Cataract Surgery"),
    ("27447","Knee Replacement"),
    ("33533","CABG Surgery"),
    ("47562","Gallbladder Removal"),
    ("27130","Hip Replacement"),
    ("29881","Knee Arthroscopy"),
    ("12001","Wound Repair"),
    ("81002","Urine Analysis"),
    ("85025","Complete Blood Count"),
    ("36415","Blood Collection"),
    ("90471","Vaccination"),
    ("90686","Influenza Vaccine")
]

df = pd.DataFrame(
    procedures,
    columns=["Procedure_Code","Procedure_Name"]
)

df.to_csv("data/raw/procedures.csv", index=False)

print(df.head())