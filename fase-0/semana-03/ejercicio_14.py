import pandas as pd
import numpy as np

datos = {
    "producto": ["Teclado", "Ratón", "Monitor", "Webcam"],
    "precio": [25, 15, np.nan, 80],
    "cantidad": [10, 20, 5, np.nan]
}

df = pd.DataFrame(datos)

print(df.isna().sum())
#print(df.isna())
#print(df)