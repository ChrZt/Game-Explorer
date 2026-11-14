from datos import cargar_datos
from busqueda import buscar_termino
from agrupado import agrupar_por_categoria
from guardado import guardar_datos, cargar_datos1
from historial import historial, mostrar_historial
from comparacion import (
    listar_publishers,
    buscar_publisher,
    filiales_de,
    comparar_publishers,
    resultado_a_filas
)
from estadisticas import (
    CAMPOS_NUMERICOS,
    buscar_maximo,
    buscar_minimo,
    calcular_promedio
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
    print("6. Cargar datos desde archivo CSV")
    print("7. Ver historial de búsquedas")
    print("8. Comparar publishers")
    print("9. Salir")
    print("=" * 42)
def menu_guardado(resultados, encabezado):
    while True:
        print("Desea guardar los resultados en un archivo CSV? (s/n)")
        guardar = input().strip().lower()

        if guardar == 's':
            nombre_archivo = input(
                "Ingrese el nombre del archivo (con extensión .csv): "
            ).strip()

            if not nombre_archivo.endswith('.csv'):
                print("El nombre del archivo debe terminar con '.csv'.")
            else:
                guardar_datos(nombre_archivo, encabezado, resultados)
                print(f"Resultados guardados en '{nombre_archivo}'.")
                break

        elif guardar == 'n':
            break

        else:
            print("Respuesta inválida. Ingresa 's' o 'n'.")

def mostrar_videojuegos(encabezado, datos):
    print(f"\nTotal de videojuegos: {len(datos)}")

    for fila in datos:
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
    nuevos_datos={"Maximos":{}, "Minimos":{}, "Promedio":promedio}
    print(f"Máximo: {maximo}")
    for nombre, valor in juegos_maximos[:10]:
        print(f"  - {nombre}: {valor}")
        nuevos_datos["Maximos"]={nombre:valor}
    if len(juegos_maximos) > 10:
        print(f"  ... y {len(juegos_maximos) - 10} juegos más.")
    print(f"\nMínimo: {minimo}")
    for nombre, valor in juegos_minimos[:10]:
        print(f"  - {nombre}: {valor}")
        nuevos_datos["Minimos"]={nombre:valor}


    print(f"\nPromedio: {promedio:.2f}")
    print(nuevos_datos)
    nuevos_encabezados = ["Minimo", "Maximo", "Promedio"]
    nuevos_datos1=[[nuevos_datos["Minimos"], nuevos_datos["Maximos"], nuevos_datos["Promedio"]]]
    print(nuevos_datos1)
    menu_guardado(nuevos_datos1, nuevos_encabezados)

def menu_agrupacion(encabezado, datos):
    print("\n--- AGRUPAR VIDEOJUEGOS ---")

    print("Campos disponibles para agrupar:")
    print("1. Platform")
    print("2. Year_of_Release")
    print("3. Genre")
    print("4. Publisher")

    opcion = input("Selecciona una columna: ").strip()

    if not opcion.isdigit():
        print("Debes introducir un número.")
        return

    indice = int(opcion) + 1

    if indice < 2 or indice >= 6:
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

    for nombre, cantidad in grupos:
        print(f"{nombre}: {cantidad} videojuegos")
    nuevos_encabezados = [categoria, "Cantidad"]
    menu_guardado(grupos, nuevos_encabezados)




def imprimir_tabla(encabezado, filas):
    print(f"{encabezado[0]:<28}{str(encabezado[1])[:30]:<32}{str(encabezado[2])[:30]:<32}")
    print("-" * 92)
    for fila in filas:
        print(f"{fila[0]:<28}{str(fila[1])[:30]:<32}{str(fila[2])[:30]:<32}")


def pedir_publisher(publishers, top, excluido):
    """Pide un publisher por número (del top) o por nombre. None = cancelar."""
    while True:
        entrada = input("Número o nombre del publisher (0 para cancelar): ").strip()

        if entrada == "0":
            return None
        if not entrada:
            print("Debes escribir un número o un nombre.")
            continue

        if entrada.isdigit():
            indice = int(entrada) - 1
            if indice < 0 or indice >= len(top):
                print("Número fuera de rango.")
                continue
            nombre = top[indice][0]
        else:
            exacto, parciales = buscar_publisher(publishers, entrada)
            if exacto is None:
                if not parciales:
                    print("No se encontró ningún publisher con ese nombre.")
                else:
                    print("No hay un publisher con ese nombre exacto. Coincidencias:")
                    for nombre_p, cantidad in parciales[:10]:
                        print(f"  - {nombre_p} ({cantidad} juegos)")
                    if len(parciales) > 10:
                        print(f"  ... y {len(parciales) - 10} más.")
                    print("Escribe el nombre completo de uno de ellos.")
                continue
            nombre = exacto
            if nombre.lower() != entrada.lower():
                print(f"'{entrada}' es filial de {nombre}; se compara como {nombre}.")

        if nombre == excluido:
            print("Elige un publisher distinto al primero.")
            continue
        return nombre


def menu_comparacion(encabezado, datos):
    publishers = listar_publishers(encabezado, datos)
    top = publishers[:20]

    print("\n--- COMPARAR PUBLISHERS ---")
    print("Empresas con más juegos (las filiales se suman a su empresa principal):")
    for i, (nombre, cantidad) in enumerate(top, start=1):
        filiales = filiales_de(nombre)
        if filiales:
            print(f"{i}. {nombre} ({cantidad} juegos, incluye {len(filiales)} filial(es))")
        else:
            print(f"{i}. {nombre} ({cantidad} juegos)")
    print(f"(Hay {len(publishers)} empresas en total; puedes escribir el nombre de cualquiera)")

    print("\nPrimer publisher:")
    publisher1 = pedir_publisher(publishers, top, None)
    if publisher1 is None:
        return

    print("\nSegundo publisher:")
    publisher2 = pedir_publisher(publishers, top, publisher1)
    if publisher2 is None:
        return

    est1, est2 = comparar_publishers(encabezado, datos, publisher1, publisher2)
    nuevos_encabezados, filas = resultado_a_filas(est1, est2)

    print()
    imprimir_tabla(nuevos_encabezados, filas)

    historial(f"comparar {publisher1} vs {publisher2}", est1['cantidad'] + est2['cantidad'])
    menu_guardado(filas, nuevos_encabezados)


def ejecutar_menu():
    try:
        encabezado, datos = cargar_datos("video_games_sales.csv")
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
                menu_guardado(resultados, encabezado)
                historial(termino, cantidad)
        elif opcion == "3":
            menu_estadisticas(encabezado, datos)

        elif opcion == "4":
            menu_agrupacion(encabezado, datos)

        elif opcion == "5":
            print(f"\nTotal de videojuegos: {len(datos)}")
        elif opcion == "6":
            nombre_archivo = input(
                "\nIngresa el nombre del archivo CSV a cargar: "
            ).strip()

            if not nombre_archivo.endswith('.csv'):
                print("El nombre del archivo debe terminar con '.csv'.")
                continue
            cargar_datos1(nombre_archivo)
        elif opcion == "7":
            mostrar_historial()
        elif opcion == "8":
            menu_comparacion(encabezado, datos)
        elif opcion == "9":
            print("\nGracias por utilizar DataLab.")
            break

        else:
            print("\nOpción inválida. Intenta nuevamente.")


if __name__ == "__main__":
    ejecutar_menu()