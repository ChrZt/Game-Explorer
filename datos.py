def cargar_datos(nombre_archivo):
    datos=[]
    with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
        encabezado = archivo.readline().strip().split(',')
        for i, linea in enumerate(archivo, start=1):
            if i>50:
                break
            valores = linea.strip()
            if valores:
                datos.append(valores.split(','))
    return encabezado, datos
