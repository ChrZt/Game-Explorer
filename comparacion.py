from agrupado import agrupar_por_categoria
from estadisticas import buscar_maximo, calcular_promedio, convertir_a_numero

# Filiales que se integran a su empresa principal: {filial: empresa}.
# Solo se incluyen casos claros (mismo nombre con sufijo regional o de división).
FILIALES = {
    'Sony Computer Entertainment Europe': 'Sony Computer Entertainment',
    'Sony Computer Entertainment America': 'Sony Computer Entertainment',
    'Sony Online Entertainment': 'Sony Computer Entertainment',
    'Activision Value': 'Activision',
    'Activision Blizzard': 'Activision',
    'Electronic Arts Victor': 'Electronic Arts',
    'Ubisoft Annecy': 'Ubisoft',
    'Codemasters Online': 'Codemasters',
    'Idea Factory International': 'Idea Factory',
}

# Columnas de ventas por región y la etiqueta con que se muestran
CAMPOS_REGION = [
    ('na_sales', 'Ventas totales NA'),
    ('eu_sales', 'Ventas totales EU'),
    ('jp_sales', 'Ventas totales JP'),
    ('other_sales', 'Ventas totales otras'),
]


def nombre_grupo(nombre):
    """Retorna la empresa principal de un publisher (él mismo si no es filial)."""
    return FILIALES.get(nombre, nombre)


def filiales_de(publisher):
    """Retorna la lista de filiales que se integran a la empresa indicada."""
    filiales = []
    for filial, principal in FILIALES.items():
        if principal == publisher:
            filiales.append(filial)
    return filiales


def listar_publishers(encabezado, datos):
    """
    Retorna una lista de [empresa, cantidad_de_juegos] ordenada de mayor a
    menor cantidad, con las filiales ya sumadas a su empresa principal.
    Ignora los registros con publisher vacío.
    """
    grupos = agrupar_por_categoria(datos, 'publisher', encabezado)
    acumulado = {}
    for nombre, cantidad in grupos:
        if nombre.strip() == '':
            continue
        principal = nombre_grupo(nombre)
        acumulado[principal] = acumulado.get(principal, 0) + cantidad

    publishers = []
    for nombre, cantidad in acumulado.items():
        publishers.append([nombre, cantidad])
    publishers.sort(key=lambda par: par[1], reverse=True)
    return publishers


def buscar_publisher(publishers, texto):
    """
    Busca una empresa por nombre dentro de la lista de listar_publishers.
    Retorna (exacto, parciales): 'exacto' es el nombre de la empresa si el
    texto coincide por completo (sin distinguir mayúsculas), o None. Si el
    texto es el nombre de una filial, 'exacto' es su empresa principal.
    'parciales' es la lista de [nombre, cantidad] cuyo nombre contiene el texto.
    """
    texto = texto.strip().lower()
    exacto = None
    parciales = []
    for nombre, cantidad in publishers:
        if nombre.lower() == texto:
            exacto = nombre
        elif texto in nombre.lower():
            parciales.append([nombre, cantidad])
    if exacto is None:
        for filial, principal in FILIALES.items():
            if filial.lower() == texto:
                exacto = principal
    return exacto, parciales


def filtrar_por_publisher(encabezado, datos, publisher):
    """Retorna las filas de la empresa indicada, incluyendo las de sus filiales."""
    col = encabezado.index('publisher')
    filtradas = []
    for fila in datos:
        if col < len(fila) and nombre_grupo(fila[col]) == publisher:
            filtradas.append(fila)
    return filtradas


def calcular_suma(encabezado, datos, campo):
    """Suma los valores numéricos válidos de un campo."""
    col = encabezado.index(campo)
    suma = 0
    for fila in datos:
        valor = convertir_a_numero(fila[col]) if col < len(fila) else None
        if valor is None:
            continue
        suma += valor
    return suma


def estadisticas_publisher(encabezado, datos, publisher):
    """
    Retorna un diccionario con las estadísticas de un publisher:
    cantidad de juegos, ventas globales totales, promedio por juego,
    juego más vendido (nombre, valor) y ventas totales por región.
    """
    juegos = filtrar_por_publisher(encabezado, datos, publisher)
    maximo, empatados = buscar_maximo(encabezado, juegos, 'global_sales')

    estadisticas = {
        'publisher': publisher,
        'cantidad': len(juegos),
        'total': calcular_suma(encabezado, juegos, 'global_sales'),
        'promedio': calcular_promedio(encabezado, juegos, 'global_sales'),
        'top': empatados[0] if empatados else None,
        'regiones': {},
    }
    for campo, etiqueta in CAMPOS_REGION:
        estadisticas['regiones'][campo] = calcular_suma(encabezado, juegos, campo)
    return estadisticas


def comparar_publishers(encabezado, datos, publisher1, publisher2):
    """Retorna las estadísticas de los dos publishers: (est1, est2)."""
    est1 = estadisticas_publisher(encabezado, datos, publisher1)
    est2 = estadisticas_publisher(encabezado, datos, publisher2)
    return est1, est2


def texto_top(top):
    """Formatea el juego más vendido como 'Nombre (valor)'."""
    if top is None:
        return 'N/A'
    return f"{top[0]} ({top[1]})"


def texto_promedio(promedio):
    """Formatea el promedio con 2 decimales, o N/A si no hay datos."""
    if promedio is None:
        return 'N/A'
    return round(promedio, 2)


def resultado_a_filas(est1, est2):
    """
    Convierte las estadísticas de los dos publishers en (encabezado, filas)
    con una fila por métrica. Sirve tanto para imprimir como para guardar
    el resultado en CSV.
    """
    encabezado = ['Métrica', est1['publisher'], est2['publisher']]
    filas = [
        ['Cantidad de juegos', est1['cantidad'], est2['cantidad']],
        ['Ventas globales totales', round(est1['total'], 2), round(est2['total'], 2)],
        ['Promedio por juego', texto_promedio(est1['promedio']), texto_promedio(est2['promedio'])],
        ['Juego más vendido', texto_top(est1['top']), texto_top(est2['top'])],
    ]
    for campo, etiqueta in CAMPOS_REGION:
        filas.append([
            etiqueta,
            round(est1['regiones'][campo], 2),
            round(est2['regiones'][campo], 2),
        ])
    return encabezado, filas
