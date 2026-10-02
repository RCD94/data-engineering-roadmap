import pandas as pd

datos = {
    "producto": ["Teclado", "Ratón", "Monitor", "Webcam", "Auriculares"],
    "categoria": ["Periférico", "Periférico", "Pantalla", "Periférico", "Periférico"],
    "precio": [25, 15, 150, 80, 40],
    "cantidad": [10, 20, 5, 4, 15]
}

df = pd.DataFrame(datos)

df["valor_total"] = df["precio"] * df["cantidad"]

totales_categoria = df.groupby("categoria")["valor_total"].sum()

print(totales_categoria)