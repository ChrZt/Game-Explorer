from datos import cargar_datos

def buscar_termino(datos, termino):
    termino = termino.lower()
    encontradas = []
    for fila in datos:
        if any(termino in valor.lower() for valor in fila):
            encontradas.append(fila)
    return encontradas, len(encontradas)


def main():
    encabezado, datos = cargar_datos('video_games_sales.csv')

    while True:
        termino = input("Ingrese un término a buscar: ").strip()

        if not termino:
            print("Debe ingresar un término.")
            continue

        break

    filas, cantidad = buscar_termino(datos, termino)

    if cantidad:
        print("\n" + " | ".join(encabezado))
        print("-" * 100)
        for fila in filas:
            print(" | ".join(fila))

    print(f"\nTotal de filas que contienen '{termino}': {cantidad}")


if __name__ == "__main__":
    main()