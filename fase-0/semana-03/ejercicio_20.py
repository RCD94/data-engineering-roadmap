import pandas as pd

df = pd.read_csv("ventas.csv")

df["valor_total"] = df["precio"] * df["cantidad"]

ventas_importantes = df[df["valor_total"] > 300]

print(ventas_importantes)

ventas_importantes.to_csv("ventas_mayores_300.csv", index=False)