# DataLab
DataLab — Sistema de consulta de videojuegos

Descripción del proyecto

DataLab es una aplicación desarrollada en Python que permite consultar y analizar información sobre videojuegos almacenada en un archivo CSV. La aplicación cuenta con una interfaz de consola que facilita la navegación entre las diferentes opciones disponibles.

Objetivo

Facilitar la búsqueda, almacenamiento, visualización y análisis de datos de videojuegos mediante funciones de consulta y cálculos estadísticos básicos.

Funcionalidades

La interfaz cuenta con siete opciones principales. La primera muestra la cantidad de videojuegos, plataformas, variables y generos cargados.La segunda permite visualizar el archivo csv donde se muestran todos los datos. La tercera permite buscar videojuegos mediante un término de búsqueda, encontrando coincidencias en los datos sin distinguir entre mayúsculas y minúsculas. La cuarta permite consultar estadísticas de un campo numérico seleccionado, incluyendo su valor máximo, mínimo y promedio, así como los videojuegos asociados a los valores máximos y mínimos. La quinta permite agrupar los videojuegos por año, plataforma, genero y compañia. La sexta hace posible comparar los datos de dos compañias de videojuegos. La septima permite ver el historial de busqueda. La octava muestra graficos con la distribucion de videojuegos por plataaforma y las ventas globales por genero. el boton azul "Exportar csv" permite guardar los resultados obtenidos en un archivo .csv. Finalmente el boton "Salir" permite cerrar la interfaz y terminar la ejecucion.

Organización de los archivos

El proyecto está organizado en varios archivos de Python. El archivo interfaz..py contiene el menú principal y gestiona la interacción con el usuario. El archivo datos.py se encarga de cargar la información del archivo CSV. El archivo busqueda.py contiene las funciones necesarias para buscar términos dentro de los registros. El archivo estadisticas.py realiza los cálculos de máximos, mínimos y promedios. El archivo agrupado.py contiene una función para agrupar y contar registros por categoría. El archivo comparacion.py permite comparar entre dos publishers aspectos como juego más vendido, ventas totales, etc. el archivo historial.py crea un registro en una carpeta nueva o una ya creada, nombrada "historial" el registro queda con fecha y hora de acciones tales como buscar y comparar. El archivo guardado.py si el usuario desea guarda un resultado dentro de la carpeta guardados/, y si no existe la crea, además cargar_datos1 permite leer los archivos guardados y mostrar su contenido con la opción seis. El gitignore evita que Git suba la carpeta __pycache__, que genera Python automáticamente. El archivo video_games_sales.csv almacena los datos utilizados por la aplicación.
Tecnologías utilizadas

Para el desarrollo del proyecto se utiliza Python como lenguaje de programación, archivos CSV para almacenar los datos y Git y GitHub para gestionar las versiones del código y facilitar el trabajo colaborativo.

Requisitos

Para ejecutar la aplicación es necesario tener Python instalado, contar con los archivos del proyecto en la carpeta correspondiente y disponer del archivo video_games_sales.csv en la ubicación esperada por el programa. Ademas de las librerias pandas, PyQt5 y matplotlib.

Instalación y ejecución

Para iniciar la aplicación, se debe abrir una terminal en la carpeta del proyecto y ejecutar el comando python interfaz.py. Una vez iniciado el programa, el usuario puede seleccionar una opción de la interfaz y obtener los resultados solicitados

Funcionamiento general

Al iniciar la aplicación, el programa carga los datos almacenados en el archivo CSV. Posteriormente, muestra una interfaz con las diferentes funcionalidades disponibles. El usuario puede consultar los registros, buscar coincidencias, calcular estadísticas y conocer la cantidad total de videojuegos. Los resultados se presentan directamente en la consola.

Consideraciones

El funcionamiento de las consultas depende de la estructura y el contenido del archivo CSV. Para realizar correctamente los cálculos estadísticos, los campos seleccionados deben contener valores numéricos válidos. La función de agrupación por categoría está disponible en el archivo agrupado.py, pero solo formará parte de las opciones de la interfaz si se integra explícitamente en el menú.

