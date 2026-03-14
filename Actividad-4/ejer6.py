import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"
deportistas = pd.read_json(url)

deportistas["estatura"] = pd.to_numeric(deportistas["estatura"], errors="coerce")

filtro = deportistas[deportistas["estatura"] > 1.85]

filtro.to_json("deportistas_estatura_mayor_1.85.json", orient="records", indent=4, force_ascii=False)

print("Archivo creado correctamente")