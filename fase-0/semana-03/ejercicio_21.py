import pandas as pd

df = pd.read_json("productos.json")

df["precio_con_iva"] = df["precio"] * 1.21

print(df)