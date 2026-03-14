import pandas as pd

df = pd.read_csv("Actividad-1/inventario.csv")
 
df["valor_total"] = df["precio"] * df["cantidad"]

df = df[["codigo", "nombre", "precio", "cantidad", "valor_total"]]

df.to_csv("inventario_actualizado.csv", index=False)

print(df)