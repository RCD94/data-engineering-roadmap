import requests
import pandas as pd

respuesta = requests.get(
    "https://jsonplaceholder.typicode.com/users"
)

datos = respuesta.json()

df = pd.DataFrame(datos)

usuarios_filtrados = df[df["id"] > 5]

resultado = usuarios_filtrados[["id", "name", "username", "email"]]

print(resultado)

resultado.to_csv("usuarios_filtrados.csv", index=False)