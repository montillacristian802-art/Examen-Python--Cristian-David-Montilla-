import pandas as pd

filtro = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

df = pd.read_json(filtro)

print(df)
