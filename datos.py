import csv
def cargar_datos(nombre_archivo):
    datos=[]
    with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
        lector = csv.reader(archivo)
        encabezado = next(lector)
        for fila in lector:
            if fila:
                datos.append(fila)
    return encabezado, datos

