import pandas as pd

df_notas = pd.read_csv(r"ERD\python\notas.csv")
print("DataFrame original:")
print(df_notas)

media = df_notas["NOTA"].mean()
max = df_notas["NOTA"].max()
min = df_notas["NOTA"].min()

print(f"\nEstadisticas:")
print(f"Media: {media:.2f}")
print(f"Maximo: {max}")
print(f"Minimo: {min}")

def categoria(nota):
    if nota >= 9:
        return "Excelente"
    elif nota >= 7:
        return "Notable"
    elif nota >= 5:
        return "Aprovado"
    else:
        return "Susependido"

df_notas["Categoria"] = df_notas["NOTA"].apply(categoria)

print("\nDataFrame amb categoria:")
print(df_notas)
