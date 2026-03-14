import csv

total_inventario = 0

with open("Actividad-1/inventario.csv", "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        codigo = fila["codigo"]
        nombre = fila["nombre"]
        precio = float(fila["precio"])
        cantidad = int(fila["cantidad"])

        total_producto = precio * cantidad
        total_inventario += total_producto

        print(f"Código: {codigo}, Nombre: {nombre}, Precio: {precio}, Cantidad: {cantidad}")

print("\nValor total del inventario:", total_inventario)