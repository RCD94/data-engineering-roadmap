import pandas as pd

datos = {
    "producto": ["Teclado", "Ratón", "Monitor", "Webcam"],
    "precio": [25, 15, 150, 80],
    "cantidad": [10, 20, 5, 4]
}

df = pd.DataFrame(datos)

df["valor_total"] = df["precio"] * df["cantidad"]

productos_caros = df[df["precio"] > 50]["valor_total"].mean()

print(productos_caros)

#Se le añade ["valor_total"].mean() arriba directamente para hacerlo más fácil
#Pero el ejercicio básico sería de esta manera para una mejor comprensión
#La primera manera representa un DF y la segunda un float
#media = productos_caros["valor_total"].mean() 
#print(media)
