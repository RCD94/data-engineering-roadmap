import requests

respuesta = requests.get("https://jsonplaceholder.typicode.com/users")

print(respuesta.status_code)
print(respuesta.json())

#requests.get(...) hace una petición GET
#requests.status_code nos dice cómo respondió el servidor