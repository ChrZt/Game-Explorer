import time
import os
import csv
from busqueda import buscar_termino
def historial(termino, cantidad):
    if not os.path.exists("historial"):
        os.makedirs("historial")
    with open(os.path.join("historial", "historial_busquedas.csv"), 'a', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        fecha_hora = time.strftime("%Y-%m-%d %H:%M:%S")
        escritor.writerow([fecha_hora, termino, f"{cantidad} resultados"])
def mostrar_historial():
    try:
        with open(os.path.join("historial", "historial_busquedas.csv"), 'r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            historial = list(lector)
            if not historial:
                print("No hay búsquedas registradas en el historial.")
                return
            print("\nHistorial de búsquedas:")
            for fila in historial:
                print(f"Fecha y hora: {fila[0]}, Término buscado: {fila[1]}, Resultados encontrados: {fila[2]}")
    except FileNotFoundError:
        print("No se encontró el archivo de historial. Aún no se han registrado búsquedas.")
def obtener_historial():
    ruta = os.path.join("historial", "historial_busquedas.csv")

    try:
        with open(ruta, 'r', newline='', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            registros = list(lector)

            return registros[::-1]

    except FileNotFoundError:
        return []
