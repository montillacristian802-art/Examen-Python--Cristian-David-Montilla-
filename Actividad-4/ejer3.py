import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"
deportistas = pd.read_json(url)

filtro = deportistas[
    (deportistas["deporte"].str.contains("ciclismo", case=False, na=False)) &
    (deportistas["edad"] >= 28) &
    (deportistas["edad"] <= 35)
]

filtro.to_json("deportistas_ciclismo_ruta.json", orient="records", indent=4, force_ascii=False)


