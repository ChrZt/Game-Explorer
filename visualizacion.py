
def ventas_por_genero(encabezado, datos):
    """Calcula las ventas globales acumuladas por género."""

    columna_genero = encabezado.index("genre")
    columna_ventas = encabezado.index("global_sales")

    ventas = {}

    for fila in datos:
        genero = fila[columna_genero]

        if genero == "":
            continue

        try:
            cantidad = float(fila[columna_ventas])
        except (ValueError, TypeError):
            continue

        ventas[genero] = ventas.get(genero, 0) + cantidad

    resultados = sorted(
        ventas.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return resultados


def cantidad_por_plataforma(encabezado, datos):
    """Calcula cuántos videojuegos hay por plataforma."""

    columna_plataforma = encabezado.index("platform")

    cantidades = {}

    for fila in datos:
        plataforma = fila[columna_plataforma]

        if plataforma == "":
            continue

        cantidades[plataforma] = cantidades.get(plataforma, 0) + 1

    resultados = sorted(
        cantidades.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # Mostrar las 8 plataformas principales y agrupar las demás.
    principales = resultados[:8]
    otras = sum(cantidad for _, cantidad in resultados[8:])

    if otras > 0:
        principales.append(("Otras", otras))

    return principales
