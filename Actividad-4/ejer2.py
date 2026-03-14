import pandas as pd 

deportistas = pd.read_json("https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json")

filtro = deportistas[deportistas["sexo"].str.contains("Femenino", case=False, na=False)]

filtro = filtro[filtro["sexo"] == "Femenino"]

filtro.to_json("deportistas_mujeres.json", orient="records", indent=4, force_ascii=False)