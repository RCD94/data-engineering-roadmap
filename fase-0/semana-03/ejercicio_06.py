import pandas as pd

datos = {
    "producto": ["Teclado", "Ratón", "Monitor"],
    "precio": [25, 15, 150],
    "cantidad": [10, 20, 5]
}

df = pd.DataFrame(datos)

df["valor_total"] = df["precio"] * df["cantidad"]

print(df)