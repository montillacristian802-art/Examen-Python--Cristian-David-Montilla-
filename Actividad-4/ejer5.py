import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

deportistas = pd.read_json(url)

# convertir edad a número
deportistas["edad"] = pd.to_numeric(deportistas["edad"], errors="coerce")

# filtro hombres
hombres = deportistas[deportistas["sexo"].str.contains("mascul", case=False, na=False)]

# deportista masculino de mayor edad
mayor_edad = hombres.loc[hombres["edad"].idxmax()]

print("Deportista masculino de mayor edad:")
print(mayor_edad)