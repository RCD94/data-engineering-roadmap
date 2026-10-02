import pandas as pd
import requests

try:
    respuesta = requests.get("https://jsonplaceholder.typicode.com/users")

    respuesta.raise_for_status()

    datos = respuesta.json()

    if not isinstance(datos, list):
        raise ValueError("La respuesta no contiene una lista de usuarios")

    df = pd.DataFrame(datos)

    columnas_necesarias = ["id", "name", "username", "email"]
    if not all(columna in df.columns for columna in columnas_necesarias):
        raise ValueError("Faltan columnas necesarias")

    df = df.rename(columns= {
        "id": "id_usuario",
        "name": "nombre",
        "username": "usuario",
        "email": "correo"
    })

    ciudades = []

    for usuario in datos:
        ciudad = usuario["address"]["city"]
        ciudades.append(ciudad)

    df["ciudad"] = ciudades

    mayores_usuarios = df[df["id_usuario"] > 5]

    usuarios_ordenados = mayores_usuarios.sort_values("nombre")

    resultado = usuarios_ordenados[
        ["id_usuario","nombre","usuario","correo","ciudad"]
    ]

    resultado.to_csv(
        "usuarios_procesados.csv",
        index=False
    )

except requests.exceptions.RequestException:
    print("Ha ocurrido un error al consultar la API.")

except ValueError:
    print("La respuesta de la API no contiene un JSON válido.")