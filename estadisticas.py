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

