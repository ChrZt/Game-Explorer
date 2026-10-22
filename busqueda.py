from datos import cargar_datos

def buscar_termino(datos, termino):
    termino = termino.lower()
    encontradas = []
    for fila in datos:
        if any(termino in valor.lower() for valor in fila):
            encontradas.append(fila)
    return encontradas, len(encontradas)

