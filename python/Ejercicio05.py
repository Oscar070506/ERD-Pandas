import pandas as pd

df = pd.read_csv(r"ERD\python\temperaturas_ciudades.csv")
print("Datos originales:\n", df, "\n")

print("Valores nulos antes de limpiar:\n", df.isnull().sum(), "\n")

df["Temperatura (°C)"].fillna(df["Temperatura (°C)"].mean(), inplace=True)

df["Ciudad"].fillna("Desconocido", inplace=True)
df["País"].fillna("Desconocido", inplace=True)

df["Fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")
df["Temperatura (°C)"] = df["Temperatura (°C)"].astype(float)

df["Temperatura (°F)"] = df["Temperatura (°C)"] * 9/5 + 32

def clasificar_temp(temp):
    if temp < 10:
        return "Frío"
    elif temp < 20:
        return "Templado"
    else:
        return "Cálido"

df["Categoría"] = df["Temperatura (°C)"].apply(clasificar_temp)

df = df.drop_duplicates()

df.to_csv("temperaturas_limpio.csv", index=False)
print("✅ Archivo limpio exportado como 'temperaturas_limpio.csv'")

print("\nDatos limpios:\n", df)
