import pandas as pd

df = pd.read_csv(r"ERD\python\alumnos.csv")

print("Las cinco primeras filas:")
print(df.head())

df_nombres = df.dropna()

df_nombres.to_csv(r"ERD\python\alumnos.csv", index=False)
df_notas = pd.read_csv(r"ERD\python\notas.csv")

print("DataFrame de nombres:")
print(df_nombres)

print("\nDataFrame de notas:")
print(df_notas)

df_merge = pd.merge(df_nombres, df_notas, on="NOMBRE", how="left")
print("\nDataFrame Mergeado")
print(df_merge)