import pandas as pd
import numpy as np

datos = {
    "producto": ["Teclado", "Ratón", "Monitor", "Webcam"],
    "precio": [25, 15, np.nan, 80],
    "cantidad": [10, 20, 5, np.nan]
}

df = pd.DataFrame(datos)

#df_rellenado = df.fillna(0)

#print(df_rellenado)

precio_medio = df["precio"].mean()

df["precio"] = df["precio"].fillna(precio_medio)

print(df)