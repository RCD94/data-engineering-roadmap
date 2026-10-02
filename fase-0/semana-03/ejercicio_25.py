import requests
import pandas as pd

try:
    respuesta = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    respuesta.raise_for_status()

    datos = respuesta.json()

    df = pd.DataFrame(datos)

    usuarios_filtrados = df[df["id"] > 5]

    resultado = usuarios_filtrados[
        ["id", "name", "username", "email"]
    ]

    print(resultado)

    resultado.to_csv("usuarios_filtrados.csv", index=False)

except requests.exceptions.RequestException:
    print("Ha ocurrido un error al consultar la API.")

except ValueError:
    print("La respuesta de la API no contiene un JSON válido.")