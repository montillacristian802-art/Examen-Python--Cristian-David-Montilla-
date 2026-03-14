import csv

productos = [
    [1, "Laptop", 2500, 5],
    [2, "Mouse", 25, 50],
    [3, "Teclado", 45, 30],
    [4, "Monitor", 300, 12],
    [5, "Impresora", 180, 8]
]

with open("inventario.csv", "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)

    escritor.writerow(["codigo", "nombre", "precio", "cantidad"])

    escritor.writerows(productos)

print("Productos registrados en inventario.csv")