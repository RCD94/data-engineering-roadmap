import pandas as pd
import numpy as np

datos = {
    "producto": ["Teclado", "Ratón", "Monitor", "Webcam", "Auriculares"],
    "categoria": ["Periférico", "Periférico", "Pantalla", "Periférico", "Periférico"],
    "precio": [25, 15, np.nan, 80, np.nan]
}

df = pd.DataFrame(datos)

df["precio"] = df["precio"].fillna(
    df.groupby("categoria")["precio"].transform("mean")
)

#media_perifericos = df[df["categoria"] == "Periférico"]["precio"].mean()

#df["precio"] = df["precio"].fillna(media_perifericos)

print(df)