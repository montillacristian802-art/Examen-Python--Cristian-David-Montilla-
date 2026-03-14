import pandas as pd 

df = pd.read_csv("Actividad-1/inventario.csv")

print("Inventario:")
print(df)

# Producto más costoso
producto_mas_costoso = df.loc[df["precio"].idxmax()]
print("\nProducto más costoso:")
print(producto_mas_costoso)

# Producto con mayor cantidad
producto_mayor_cantidad = df.loc[df["cantidad"].idxmax()]
print("\nProducto con mayor cantidad:")
print(producto_mayor_cantidad) 