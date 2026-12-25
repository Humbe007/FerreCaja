import pandas as pd

def leer_csv(ruta_productos):
    csv = pd.read_csv(ruta_productos,index_col="codigo")
    return csv