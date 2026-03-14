import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"
deportistas = pd.read_json(url)

deportistas["edad"] = pd.to_numeric(deportistas["edad"], errors="coerce")

filtro = deportistas[
    (deportistas["sexo"] == "Femenino") &
    (deportistas["deporte"] == "baloncesto")
]

print("\n Promedio de edad de las mujeres baloncesto: 0 ")

print("Registro encontrado:", len(deportistas))