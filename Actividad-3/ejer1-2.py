import json

productos = [
    {
        "departamento": "Antioquia",
        "cantidad_votantes_hombres": 1200000,
        "cantidad_votantes_mujeres": 1300000
    },
    {
        "departamento": "Cundinamarca",
        "cantidad_votantes_hombres": 800000,
        "cantidad_votantes_mujeres": 850000
    },
    {
        "departamento": "Valle del Cauca",
        "cantidad_votantes_hombres": 900000,
        "cantidad_votantes_mujeres": 950000
    },
    {
        "departamento": "Atlantico",
        "cantidad_votantes_hombres": 600000,
        "cantidad_votantes_mujeres": 650000
    },
    {
        "departamento": "Santander",
        "cantidad_votantes_hombres": 500000,
        "cantidad_votantes_mujeres": 520000
    },
    {
        "departamento": "Bolivar",
        "cantidad_votantes_hombres": 450000,
        "cantidad_votantes_mujeres": 470000
    },
    {
        "departamento": "Narino",
        "cantidad_votantes_hombres": 400000,
        "cantidad_votantes_mujeres": 420000
    },
    {
        "departamento": "Cordoba",
        "cantidad_votantes_hombres": 350000,
        "cantidad_votantes_mujeres": 360000
    },
    {
        "departamento": "Tolima",
        "cantidad_votantes_hombres": 300000,
        "cantidad_votantes_mujeres": 320000
    },
    {
        "departamento": "Magdalena",
        "cantidad_votantes_hombres": 280000,
        "cantidad_votantes_mujeres": 290000
    }
]


with open("elecciones.json", "w", encoding="utf-8") as archivo:
    json.dump(productos, archivo, indent=4)

print("Archivo elecciones.json creado")
