import pandas as pd

from claims_generator import ClaimGenerator

generator = ClaimGenerator()

claims = []

NUMBER_OF_CLAIMS = 100000

print("Generating Healthcare Claims...\n")

for i in range(1, NUMBER_OF_CLAIMS + 1):

    claims.append(generator.generate_claim(i))

    if i % 10000 == 0:
        print(f"{i:,} claims generated...")

df = pd.DataFrame(claims)

df.to_csv(
    "data/raw/claims.csv",
    index=False
)

print("\n===================================")
print("Claims Dataset Generated Successfully!")
print("===================================")
print(f"Total Claims : {len(df):,}")
print("Saved to     : data/raw/claims.csv")
print(df.head())