import pandas as pd

df = pd.read_csv("ventas.csv")

df["valor_total"] = df["precio"] * df["cantidad"]

print(df)

df.to_csv("ventas_procesadas.csv", index=False)

#index hace que a la hora de guardar el archivo no almacene también el índice [0,1,2,3...]