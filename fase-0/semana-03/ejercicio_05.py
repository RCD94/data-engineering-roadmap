import pandas as pd

datos = {
    "producto": ["Teclado", "Ratón", "Monitor"],
    "precio": [25, 15, 150],
    "cantidad": [10, 20, 5]
}

df = pd.DataFrame(datos)

productos_caros = df[df["precio"] > 50]

print(productos_caros)