import json

with open("Actividad-3/elecciones.json", "r", encoding="utf-8") as archivo:
    datos = json.load(archivo)

resultado = []

for d in datos:
    hombres = d["cantidad_votantes_hombres"]
    mujeres = d["cantidad_votantes_mujeres"]

    if mujeres > hombres:
        total = hombres + mujeres
        porcentaje_hombres = hombres / total
        porcentaje_mujeres = mujeres / total

        nuevo = {
            "Departamento": d["departamento"],
            "Cantidad_Votantes_Hombres": hombres,
            "Cantidad_Votantes_Mujeres": mujeres,
            "Total_Votantes": total,
            "Porcentaje_Hombres": round(porcentaje_hombres, 2),
            "Porcentaje_Mujeres": round(porcentaje_mujeres, 2)
        }

        resultado.append(nuevo)

with open("mayoria_mujeres_departamento.json", "w", encoding="utf-8") as archivo:
    json.dump(resultado, archivo, indent=4)

print("Archivo creado correctamente")