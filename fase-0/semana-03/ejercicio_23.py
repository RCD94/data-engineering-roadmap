import requests
import pandas as pd

respuesta = requests.get("https://jsonplaceholder.typicode.com/users")

datos = respuesta.json()

df = pd.DataFrame(datos)

#print(df[["name", "username", "email"]])

usuarios_filtrados = df[df["id"] > 5]

print(usuarios_filtrados[["name", "username", "email"]])