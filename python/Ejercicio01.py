import pandas as pd

data = {
    "Nom": ["Anna", "Jordi", "Marta", "Pau", "Anna", None],
    "Edat": [20, None, 22, 21, 20, None],
    "Nota": [8.5, 6.0, None, 9.0, 8.5, 5.0],
    "Preu": ["12.5", "8.0", "10.0", None, "12.5", "7.5"]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# Delete empty rows
df_withoutNulls = df.dropna()
print("\nNo empty rows DataFrame\n", df_withoutNulls)

# Switch null values by avarage
df["Edat"] = df["Edat"].fillna(df["Edat"].mean())
df["Nota"] = df["Nota"].fillna(df["Nota"].mean())
df["Preu"] = df["Preu"].fillna(df["Preu"].astype(float).mean())

# Delete duplicated values
df = df.drop_duplicates()

# Change Var types 
df["Preu"] = df["Preu"].astype(float)

# A single column has prices as a text ("12.5", "8.0")
mitjana_preu = df["Preu"].mean()

# Change to float and caluclate the avarage  
print("\nDataFrame netejat:")
print(df)
print(f"\nMitjana del preu: {mitjana_preu:.2f}")