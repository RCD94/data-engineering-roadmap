import requests
import pandas as pd

try:
    # 1. EXTRAER
    respuesta = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    respuesta.raise_for_status()

    datos = respuesta.json()

    # 2. VALIDAR
    if not isinstance(datos, list):
        raise ValueError("La respuesta no contiene una lista de usuarios.")

    # 3. TRANSFORMAR
    df = pd.DataFrame(datos)

    columnas_necesarias = ["id", "name", "username", "email"]

    if not all(columna in df.columns for columna in columnas_necesarias):
        raise ValueError("Faltan columnas necesarias.")

    df = df.rename(columns={
            "id": "id_usuario",
            "name": "nombre",
            "username": "usuario",
            "email": "correo"
        })

    usuarios_filtrados = df[df["id_usuario"] > 5]

    resultado = usuarios_filtrados[
        ["id_usuario", "nombre", "usuario", "correo"]
    ]

    # 4. CARGAR
    resultado.to_csv(
        "usuarios_filtrados.csv", 
        index=False
    )

except requests.exceptions.RequestException:
    print("Ha ocurrido un error al consultar la API.")

except ValueError:
    print("La respuesta de la API no contiene un JSON válido.")