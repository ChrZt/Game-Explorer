from datos import cargar_datos

# Campos numéricos sobre los que se pueden calcular estadísticas
CAMPOS_NUMERICOS = ['year', 'na_sales', 'eu_sales', 'jp_sales',
                    'other_sales', 'global_sales']


def convertir_a_numero(texto):
    """Convierte un texto a float. Retorna None si no es un número válido."""
    try:
        return float(texto)
    except ValueError:
        return None


def clave_nombre(par):
    """Clave de ordenamiento alfabético (sin distinguir mayúsculas) por nombre."""
    return par[0].lower()


def formatear_valor(campo, valor):
    """El año se muestra como entero (2006) y las ventas tal cual (41.49)."""
    if campo == 'year':
        return int(valor)
    return round(valor, 2)


def buscar_maximo(encabezado, datos, campo):
    """
    Recorre los datos y retorna (valor_maximo, empatados), donde empatados es
    una lista de tuplas (nombre, valor) de TODOS los juegos con ese máximo,
    ordenada alfabéticamente. Retorna (None, []) si no hay datos válidos.
    """
    col = encabezado.index(campo)
    col_nombre = encabezado.index('name')
    maximo = None
    empatados = []

    for fila in datos:
        valor = convertir_a_numero(fila[col]) if col < len(fila) else None
        if valor is None:
            continue
        if maximo is None or valor > maximo:
            maximo = valor
            empatados = [(fila[col_nombre], formatear_valor(campo, valor))]
        elif valor == maximo:
            empatados.append((fila[col_nombre], formatear_valor(campo, valor)))

    empatados.sort(key=clave_nombre)
    return maximo, empatados


def buscar_minimo(encabezado, datos, campo):
    """Igual que buscar_maximo, pero para el valor mínimo."""
    col = encabezado.index(campo)
    col_nombre = encabezado.index('name')
    minimo = None
    empatados = []

    for fila in datos:
        valor = convertir_a_numero(fila[col]) if col < len(fila) else None
        if valor is None:
            continue
        if minimo is None or valor < minimo:
            minimo = valor
            empatados = [(fila[col_nombre], formatear_valor(campo, valor))]
        elif valor == minimo:
            empatados.append((fila[col_nombre], formatear_valor(campo, valor)))

    empatados.sort(key=clave_nombre)
    return minimo, empatados


def calcular_promedio(encabezado, datos, campo):
    """Retorna el promedio del campo, o None si no hay datos válidos."""
    col = encabezado.index(campo)
    suma = 0
    cantidad = 0

    for fila in datos:
        valor = convertir_a_numero(fila[col]) if col < len(fila) else None
        if valor is None:
            continue
        suma += valor
        cantidad += 1

    if cantidad == 0:
        return None
    return suma / cantidad


def mostrar_estadisticas(encabezado, datos, campo):
    """Imprime máximo, mínimo (con empates) y promedio del campo indicado."""
    if campo not in CAMPOS_NUMERICOS:
        print(f"Campo no válido. Opciones: {', '.join(CAMPOS_NUMERICOS)}")
        return

    maximo, juegos_max = buscar_maximo(encabezado, datos, campo)
    minimo, juegos_min = buscar_minimo(encabezado, datos, campo)
    promedio = calcular_promedio(encabezado, datos, campo)

    if maximo is None:
        print(f"No hay datos válidos en '{campo}'.")
        return

    print(f"\nEstadísticas de '{campo}'")
    print(f"Máximo ({formatear_valor(campo, maximo)}):")
    for nombre, valor in juegos_max:
        print(f"  ({nombre}, {valor})")
    print(f"Mínimo ({formatear_valor(campo, minimo)}):")
    for nombre, valor in juegos_min:
        print(f"  ({nombre}, {valor})")
    print(f"Promedio: {round(promedio, 2)}")


if __name__ == "__main__":
    # Prueba rápida
    encabezado, datos = cargar_datos('video_games_sales.csv')
    for campo in CAMPOS_NUMERICOS:
        mostrar_estadisticas(encabezado, datos, campo)
