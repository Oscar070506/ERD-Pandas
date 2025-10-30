import pandas as pd

data = {
    "Nom": ["Anna", "Jordi", "Marta", "Pau", "Jesus", "Maria"],
    "Nota": [8.5, 6.0, 10, 9.0, 8.5, 5.0],
    "Resultat": [3, 7, 10, 3, 3, 8]
}

df_notes = pd.DataFrame(data)
print("Original DataFrame:\n", df_notes)

df_notes["Resultat"] = df_notes["Nota"].apply(lambda x: "Aprovat" if x >= 5 else "Suspès")

df_ordenat = df_notes.sort_values(by="Nota", ascending=False)
print("\nAlumnes ordenats per nota (descendent):")
print(df_ordenat)

vendes = {
    "Producte": ["Llibre", "Motxilla", "Boligraf", "Ordinador", "Carpeta"],
    "Quantitat": [5, 12, 25, 3, 15],
    "Preu": [10.0, 35.0, 1.5, 600.0, 3.0]
}

df_vendes = pd.DataFrame(vendes)
print("\nDataFrame de vendes:")
print(df_vendes)

df_filtrat = df_vendes[df_vendes["Quantitat"] > 10]
print("\nProductes amb mes de 10 unitats venudes:")
print(df_filtrat)