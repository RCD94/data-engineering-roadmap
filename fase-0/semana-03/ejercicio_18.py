import pandas as pd

df = pd.read_csv("ventas.csv")

df["valor_total"] = df["precio"] * df["cantidad"]

print(df)