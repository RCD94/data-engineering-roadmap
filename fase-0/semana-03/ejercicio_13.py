import pandas as pd

datos = {
    "producto": ["Teclado", "Ratón", "Monitor", "Webcam", "Auriculares"],
    "categoria": ["Periférico", "Periférico", "Pantalla", "Periférico", "Periférico"],
    "precio": [25, 15, 150, 80, 40],
    "cantidad": [10, 20, 5, 4, 15]
}

df = pd.DataFrame(datos)

df["valor_total"] = df["precio"] * df["cantidad"]

productos_filtrados = df[df["precio"] > 20]

productos_ordenados = productos_filtrados.sort_values(
    "valor_total",
    ascending=False
)

print(productos_ordenados)