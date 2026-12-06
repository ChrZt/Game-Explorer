
import pandas as pd

def cargar_datos(nombre_archivo):
    dataframe = pd.read_csv(nombre_archivo)

    encabezado = dataframe.columns.tolist()
    datos = dataframe.fillna("").astype(str).values.tolist()

    return encabezado, datos
