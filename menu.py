
import os
from datos import cargar_datos
from busqueda import buscar_termino
from agrupado import agrupar_por_categoria
from estadisticas import (
    CAMPOS_NUMERICOS,
    buscar_maximo,
    buscar_minimo,
    calcular_promedio
)


# Ruta del archivo CSV
RUTA = os.path.join(
    os.path.dirname(__file__),
    "video_games_sales.csv"
)


def mostrar_menu():
    print("\n" + "=" * 42)
    print("          DATALAB - VIDEOJUEGOS")
    print("=" * 42)
    print("1. Mostrar videojuegos")
    print("2. Buscar videojuegos")
    print("3. Consultar estadísticas")
    print("4. Agrupar videojuegos")
    print("5. Consultar cantidad de videojuegos")
    print("6. Salir")
    print("=" * 42)


def mostrar_videojuegos(encabezado, datos):
    print(f"\nTotal de videojuegos: {len(datos)}")

    # Mostrar los primeros 10 registros
    for fila in datos[:10]:
        print("-" * 42)

        for columna, valor in zip(encabezado, fila):
            print(f"{columna}: {valor}")


def buscar_videojuego(encabezado, datos):
    nombre = input(
        "\nEscribe el nombre del videojuego: "
    ).strip().lower()

    if not nombre:
        print("Debes escribir un nombre.")
        return

    encontrados = 0

    for fila in datos:
        if len(fila) > 1 and nombre in fila[1].lower():
            print("\n" + "-" * 42)

            for columna, valor in zip(encabezado, fila):
                print(f"{columna}: {valor}")

            encontrados += 1

    if encontrados == 0:
        print("No se encontraron videojuegos con ese nombre.")
    else:
        print(f"\nResultados encontrados: {encontrados}")


def menu_estadisticas(encabezado, datos):
    campos_disponibles = [
        campo for campo in CAMPOS_NUMERICOS
        if campo in encabezado
    ]

    if not campos_disponibles:
        print("No se encontraron campos numéricos compatibles.")
        return

    print("\n--- ESTADÍSTICAS DE VIDEOJUEGOS ---")

    for i, campo in enumerate(campos_disponibles, start=1):
        print(f"{i}. {campo}")

    print("0. Volver al menú principal")

    opcion = input("Selecciona un campo: ").strip()

    if opcion == "0":
        return

    if not opcion.isdigit():
        print("Debes introducir un número válido.")
        return

    indice = int(opcion) - 1

    if indice < 0 or indice >= len(campos_disponibles):
        print("Opción fuera de rango.")
        return

    campo = campos_disponibles[indice]

    print(f"\nEstadísticas de {campo}")

    maximo, juegos_maximos = buscar_maximo(
        encabezado, datos, campo
    )
    minimo, juegos_minimos = buscar_minimo(
        encabezado, datos, campo
    )
    promedio = calcular_promedio(
        encabezado, datos, campo
    )

    if maximo is None or minimo is None or promedio is None:
        print("No hay valores numéricos válidos para este campo.")
        return

    print(f"Máximo: {maximo}")
    for nombre, valor in juegos_maximos[:10]:
        print(f"  - {nombre}: {valor}")

    if len(juegos_maximos) > 10:
        print(f"  ... y {len(juegos_maximos) - 10} juegos más.")

    print(f"\nMínimo: {minimo}")
    for nombre, valor in juegos_minimos[:10]:
        print(f"  - {nombre}: {valor}")

    if len(juegos_minimos) > 10:
        print(f"  ... y {len(juegos_minimos) - 10} juegos más.")

    print(f"\nPromedio: {promedio:.2f}")


def menu_agrupacion(encabezado, datos):
    print("\n--- AGRUPAR VIDEOJUEGOS ---")

    for i, columna in enumerate(encabezado, start=1):
        print(f"{i}. {columna}")

    opcion = input("Selecciona una columna: ").strip()

    if not opcion.isdigit():
        print("Debes introducir un número.")
        return

    indice = int(opcion) - 1

    if indice < 0 or indice >= len(encabezado):
        print("Opción fuera de rango.")
        return

    categoria = encabezado[indice]

    try:
        grupos = agrupar_por_categoria(
            datos, categoria, encabezado
        )
    except ValueError as error:
        print(f"No se pudo agrupar: {error}")
        return

    print(f"\nResultados agrupados por {categoria}:")

    for nombre, cantidad in grupos[:15]:
        print(f"{nombre}: {cantidad} videojuegos")

    if len(grupos) > 15:
        print(f"Se muestran 15 de {len(grupos)} grupos.")


def ejecutar_menu():
    try:
        encabezado, datos = cargar_datos(RUTA)
        encabezado = [col.strip().lower() for col in encabezado]
    except FileNotFoundError:
        print("Error: no se encontró el archivo CSV.")
        print("Verifica que esté en la carpeta del proyecto.")
        return

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            mostrar_videojuegos(encabezado, datos)

        
        elif opcion == "2":
            termino = input(
                "\nEscribe el término que deseas buscar: "
            ).strip()

            if not termino:
                print("Debes escribir un término para buscar.")
                continue

            resultados, cantidad = buscar_termino(
                datos, termino
            )

            if cantidad == 0:
                print("\nNo se encontraron coincidencias.")
            else:
                print(f"\nResultados encontrados: {cantidad}")

                for fila in resultados[:10]:
                    print("-" * 40)

                    for columna, valor in zip(encabezado, fila):
                        print(f"{columna}: {valor}")

                if cantidad > 10:
                    print(
                        f"\nSe muestran 10 de {cantidad} resultados."
                    )


        elif opcion == "3":
            menu_estadisticas(encabezado, datos)

        elif opcion == "4":
            menu_agrupacion(encabezado, datos)

        elif opcion == "5":
            print(f"\nTotal de videojuegos: {len(datos)}")

        elif opcion == "6":
            print("\nGracias por utilizar DataLab.")
            break

        else:
            print("\nOpción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    ejecutar_menu()
