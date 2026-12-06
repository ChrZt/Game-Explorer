import os
import csv
def guardar_datos(nombre_archivo, encabezado, datos):
    if not os.path.exists("guardados"):
        os.makedirs("guardados")
    with open(os.path.join("guardados", nombre_archivo), 'x', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezado)
        escritor.writerows(datos)

def cargar_datos1(nombre_archivo):
    try:
      os.chdir("guardados")
    except FileNotFoundError:
        print("La carpeta 'guardados' no existe.")
        return None, None
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            for fila in lector:
                print(fila)
    except FileNotFoundError:
        print(f"El archivo '{nombre_archivo}' no se encontró en la carpeta 'guardados'.")
        return None, None
def exportar_csv(ruta, encabezado, datos):
    with open(ruta, 'w', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezado)
        escritor.writerows(datos)

def exportar_csv(ruta, encabezado, datos):
    with open(ruta, 'w', newline='', encoding='utf-8-sig') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezado)
        escritor.writerows(datos)

