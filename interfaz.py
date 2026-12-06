
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QVBoxLayout, QPushButton,
    QLabel, QFrame, QStackedWidget,
    QGridLayout, QMessageBox, QTableWidget,
    QTableWidgetItem, QLineEdit, QHeaderView,
    QComboBox, QPlainTextEdit
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from datos import cargar_datos
from estadisticas import (
    CAMPOS_NUMERICOS,
    buscar_maximo,
    buscar_minimo,
    calcular_promedio
)
from busqueda import buscar_termino
from historial import historial, obtener_historial
from agrupado import agrupar_por_categoria
from comparacion import (
    listar_publishers,
    comparar_publishers,
    resultado_a_filas
)

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from visualizacion import ventas_por_genero, cantidad_por_plataforma
from PyQt5.QtWidgets import QFileDialog, QInputDialog
from guardado import exportar_csv

class DataLabHub(QMainWindow):                            
    def __init__(self):
        super().__init__()

        self.setWindowTitle("DataLab Hub")
        self.setMinimumSize(1100, 700)

        # Cargar el dataset
        ruta = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "video_games_sales copy.csv"
        )

        try:
            self.encabezado, self.datos = cargar_datos(ruta)
        except Exception as error:
            QMessageBox.critical(
                self, "Error al cargar datos", str(error)
            )
            self.encabezado, self.datos = [], []
        # Configuración de la tabla
        self.registros_por_pagina = 50
        self.pagina_actual = 0
        self.videojuegos_filtrados = self.datos
        # Widget principal
        central = QWidget()
        self.setCentralWidget(central)

        layout_principal = QHBoxLayout(central)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.setSpacing(0)

        # Menú lateral
        self.menu_lateral = QFrame()
        self.menu_lateral.setFixedWidth(235)
        self.menu_lateral.setStyleSheet("""
            QFrame {
                background-color: #17243A;
                border: none;
            }
        """)

        menu_layout = QVBoxLayout(self.menu_lateral)
        menu_layout.setContentsMargins(18, 25, 18, 20)
        menu_layout.setSpacing(10)

        titulo = QLabel("🎮 DataLab Hub")
        titulo.setFont(QFont("Arial", 18, QFont.Bold))
        titulo.setStyleSheet("color: white;")
        menu_layout.addWidget(titulo)

        subtitulo = QLabel("VIDEO GAME ANALYTICS")
        subtitulo.setStyleSheet("color: #91A4BE;")
        menu_layout.addWidget(subtitulo)

        menu_layout.addSpacing(25)

        self.paginas = QStackedWidget()

        opciones = [
            "Inicio",
            "Videojuegos",
            "Búsqueda",
            "Estadísticas",
            "Agrupaciones",
            "Comparaciones",
            "Historial",
            "Visualizaciones"
        ]

        self.botones = []

        for i, opcion in enumerate(opciones):
            boton = QPushButton(opcion)
            boton.setCursor(Qt.PointingHandCursor)
            boton.setFixedHeight(43)
            boton.setStyleSheet("""
                QPushButton {
                    color: #D1D9E5;
                    background-color: transparent;
                    text-align: left;
                    padding-left: 15px;
                    border-radius: 7px;
                    font-size: 14px;
                }

                QPushButton:hover {
                    background-color: #263B59;
                    color: white;
                }
            """)

            boton.clicked.connect(
                lambda checked, indice=i:
                self.cambiar_pagina(indice)
            )

            menu_layout.addWidget(boton)
            self.botones.append(boton)

            pagina = self.crear_pagina(opcion)
            self.paginas.addWidget(pagina)
        
        # Botón para exportar resultados
        self.boton_exportar = QPushButton("Exportar CSV")
        self.boton_exportar.setFixedHeight(43)
        self.boton_exportar.setCursor(Qt.PointingHandCursor)

        self.boton_exportar.setStyleSheet("""
            QPushButton {
                color: white;
                background-color: #2563EB;
                border-radius: 7px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1D4ED8;
            }
        """)

        self.boton_exportar.clicked.connect(
            self.exportar_resultados
        )

        menu_layout.addWidget(self.boton_exportar)

        # Botón para salir de la aplicación
        # Botón para salir de la aplicación
        self.boton_salir = QPushButton("Salir")
        self.boton_salir.setStyleSheet("""
            QPushButton {
                background-color: #c0392b;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #e74c3c;
            }

            QPushButton:pressed {
                background-color: #922b21;
            }
        """)
        self.boton_salir.clicked.connect(self.close)
        menu_layout.addWidget(self.boton_salir)

        menu_layout.addStretch()

        integrantes = QLabel(
            "INTEGRANTES\n\n"
            "Enrique Vargas\n"
            "Santiago Giraldo\n"
            "Maximo Quiñones\n"
            "Christopher Galindo"
        )

        integrantes.setWordWrap(True)
        integrantes.setStyleSheet("""
            color: #AAB8CC;
            font-size: 11px;
            border-top: 1px solid #40516B;
            padding-top: 15px;
        """)

        menu_layout.addWidget(integrantes)

        # Panel principal
        panel = QWidget()
        panel.setStyleSheet("""
            QWidget {
                background-color: #F3F5F9;
                color: #1E293B;
            }
        """)

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(30, 25, 30, 25)

        panel_layout.addWidget(self.paginas)

        layout_principal.addWidget(self.menu_lateral)
        layout_principal.addWidget(panel)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #F3F5F9;
            }
        """)

        self.cambiar_pagina(0)
    def ejecutar_busqueda(self):

        termino = self.entrada_busqueda.text().strip()

        if not termino:
            self.etiqueta_resultados.setText(
                "Escribe un término para realizar la búsqueda."
            )
            self.tabla_busqueda.setRowCount(0)
            return

        encontradas, cantidad = buscar_termino(
            self.datos, termino
        )

        self.etiqueta_resultados.setText(
            f"Se encontraron {cantidad:,} resultados."
        )

        self.tabla_busqueda.setRowCount(len(encontradas))

        for fila_indice, videojuego in enumerate(encontradas):
            for columna_indice, valor in enumerate(videojuego):

                elemento = QTableWidgetItem(valor)

                self.tabla_busqueda.setItem(
                    fila_indice,
                    columna_indice,
                    elemento
                )

        # Registrar búsqueda en el historial
        historial(termino, cantidad)
        # Actualizar la tabla del historial si ya existe
        if hasattr(self, "tabla_historial"):
            self.actualizar_historial()
    def actualizar_agrupaciones(self):

        categoria = self.selector_agrupaciones.currentText()

        grupos = agrupar_por_categoria(
            self.datos,
            categoria,
            self.encabezado
        )

        self.etiqueta_agrupaciones.setText(
            f"Se encontraron {len(grupos):,} categorías diferentes."
        )

        self.tabla_agrupaciones.setRowCount(len(grupos))

        for fila_indice, grupo in enumerate(grupos):

            nombre_categoria = str(grupo[0])
            cantidad = str(grupo[1])

            self.tabla_agrupaciones.setItem(
                fila_indice,
                0,
                QTableWidgetItem(nombre_categoria)
            )

            self.tabla_agrupaciones.setItem(
                fila_indice,
                1,
                QTableWidgetItem(cantidad)
            )
    def crear_pagina(self, nombre):

        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setAlignment(Qt.AlignTop)
        layout.setSpacing(20)

        titulo = QLabel(nombre)
        titulo.setFont(QFont("Arial", 23, QFont.Bold))
        layout.addWidget(titulo)

        if nombre == "Inicio":

            descripcion = QLabel(
                "Bienvenido a DataLab Hub. "
                "Explora y analiza información del mundo "
                "de los videojuegos."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            tarjetas = QGridLayout()
            tarjetas.setSpacing(15)

            columna_plataforma = self.encabezado.index("platform")
            columna_genero = self.encabezado.index("genre")

            total_plataformas = len(set(
                fila[columna_plataforma]
                for fila in self.datos
                if fila[columna_plataforma]
            ))

            total_generos = len(set(
                fila[columna_genero]
                for fila in self.datos
                if fila[columna_genero]
            ))

            indicadores = [
                ("Videojuegos", f"{len(self.datos):,}"),
                ("Variables", str(len(self.encabezado))),
                ("Plataformas", str(total_plataformas)),
                ("Géneros", str(total_generos))
]

            for i, (nombre, valor) in enumerate(indicadores):
                tarjeta = QFrame()
                tarjeta.setStyleSheet("""
                    QFrame {
                        background-color: white;
                        border-radius: 10px;
                    }
                """)

                tarjeta_layout = QVBoxLayout(tarjeta)

                etiqueta_nombre = QLabel(nombre)
                etiqueta_nombre.setStyleSheet(
                    "color: #64748B; font-size: 13px;"
                )

                etiqueta_valor = QLabel(valor)
                etiqueta_valor.setFont(
                    QFont("Arial", 22, QFont.Bold)
                )

                tarjeta_layout.addWidget(etiqueta_nombre)
                tarjeta_layout.addWidget(etiqueta_valor)

                tarjetas.addWidget(tarjeta, i // 2, i % 2)

            layout.addLayout(tarjetas) 

        elif nombre == "Videojuegos":

            # Buscador
            self.busqueda_videojuegos = QLineEdit()
            self.busqueda_videojuegos.setPlaceholderText(
                "Buscar videojuego por nombre..."
            )
            self.busqueda_videojuegos.setFixedHeight(40)
            self.busqueda_videojuegos.setStyleSheet("""
                QLineEdit {
                    background-color: white;
                    border: 1px solid #CBD5E1;
                    border-radius: 7px;
                    padding: 8px;
                    font-size: 13px;
                }
            """)

            self.busqueda_videojuegos.textChanged.connect(
                self.filtrar_videojuegos
            )

            layout.addWidget(self.busqueda_videojuegos)

            # Tabla de videojuegos
            self.tabla_videojuegos = QTableWidget()
            self.tabla_videojuegos.setColumnCount(
                len(self.encabezado)
            )
            self.tabla_videojuegos.setHorizontalHeaderLabels(
                self.encabezado
            )

            self.tabla_videojuegos.setEditTriggers(
                QTableWidget.NoEditTriggers
            )
            self.tabla_videojuegos.setSelectionBehavior(
                QTableWidget.SelectRows
            )
            self.tabla_videojuegos.setAlternatingRowColors(True)

            self.tabla_videojuegos.horizontalHeader().setSectionResizeMode(
                QHeaderView.Interactive
            )
            self.tabla_videojuegos.horizontalHeader().setStretchLastSection(
                True
            )

            self.tabla_videojuegos.setStyleSheet("""
                QTableWidget {
                    background-color: white;
                    alternate-background-color: #F1F5F9;
                    border: none;
                    gridline-color: #E2E8F0;
                    font-size: 12px;
                }

                QHeaderView::section {
                    background-color: #E2E8F0;
                    padding: 8px;
                    border: none;
                    font-weight: bold;
                }
            """)

            layout.addWidget(self.tabla_videojuegos)

            # Navegación
            navegacion = QHBoxLayout()

            self.boton_anterior = QPushButton("Anterior")
            self.boton_siguiente = QPushButton("Siguiente")

            self.boton_anterior.clicked.connect(
                self.pagina_anterior
            )

            self.boton_siguiente.clicked.connect(
                self.pagina_siguiente
            )

            self.etiqueta_pagina = QLabel()

            navegacion.addWidget(self.boton_anterior)
            navegacion.addStretch()
            navegacion.addWidget(self.etiqueta_pagina)
            navegacion.addStretch()
            navegacion.addWidget(self.boton_siguiente)

            layout.addLayout(navegacion)

            self.actualizar_tabla_videojuegos()
        elif nombre == "Búsqueda":

            descripcion = QLabel(
                "Busca videojuegos por nombre, plataforma, "
                "género, distribuidora o cualquier variable."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            # Campo de búsqueda
            self.entrada_busqueda = QLineEdit()
            self.entrada_busqueda.setPlaceholderText(
                "Escribe el término que deseas buscar..."
            )
            self.entrada_busqueda.setFixedHeight(40)

            layout.addWidget(self.entrada_busqueda)

            # Botón de búsqueda
            self.boton_buscar = QPushButton("Buscar")
            self.boton_buscar.setFixedHeight(40)
            self.boton_buscar.clicked.connect(
                self.ejecutar_busqueda
            )

            layout.addWidget(self.boton_buscar)

            # Cantidad de resultados
            self.etiqueta_resultados = QLabel(
                "Ingresa un término para comenzar."
            )
            layout.addWidget(self.etiqueta_resultados)

            # Tabla de resultados
            self.tabla_busqueda = QTableWidget()
            self.tabla_busqueda.setColumnCount(
                len(self.encabezado)
            )
            self.tabla_busqueda.setHorizontalHeaderLabels(
                self.encabezado
            )
            self.tabla_busqueda.setEditTriggers(
                QTableWidget.NoEditTriggers
            )
            self.tabla_busqueda.setAlternatingRowColors(True)

            self.tabla_busqueda.horizontalHeader().setSectionResizeMode(
                QHeaderView.Interactive
            )
            self.tabla_busqueda.horizontalHeader().setStretchLastSection(
                True
            )

            layout.addWidget(self.tabla_busqueda)
        elif nombre == "Estadísticas":

            descripcion = QLabel(
                "Analiza los valores máximos, mínimos y promedios "
                "de las variables del dataset."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            # Selector de variable
            etiqueta = QLabel("Selecciona una variable:")
            layout.addWidget(etiqueta)

            self.selector_estadisticas = QComboBox()
            self.selector_estadisticas.addItems(CAMPOS_NUMERICOS)
            self.selector_estadisticas.setFixedHeight(40)

            layout.addWidget(self.selector_estadisticas)

            # Área donde se mostrarán los resultados
            self.resultado_estadisticas = QPlainTextEdit()
            self.resultado_estadisticas.setReadOnly(True)
            self.resultado_estadisticas.setStyleSheet("""
                QPlainTextEdit {
                    background-color: white;
                    border: none;
                    border-radius: 10px;
                    padding: 15px;
                    font-size: 13px;
                    color: #1E293B;
                }
            """)

            layout.addWidget(self.resultado_estadisticas)

            # Actualizar resultados cuando cambie la variable
            self.selector_estadisticas.currentTextChanged.connect(
                self.actualizar_estadisticas
            )

            self.actualizar_estadisticas()

        elif nombre == "Historial":

            descripcion = QLabel(
                "Consulta las búsquedas realizadas anteriormente."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            self.tabla_historial = QTableWidget()
            self.tabla_historial.setColumnCount(3)

            self.tabla_historial.setHorizontalHeaderLabels([
                "Fecha y hora",
                "Término buscado",
                "Resultados"
            ])

            self.tabla_historial.setEditTriggers(
                QTableWidget.NoEditTriggers
            )

            self.tabla_historial.setAlternatingRowColors(True)

            self.tabla_historial.horizontalHeader().setSectionResizeMode(
                QHeaderView.Stretch
            )

            layout.addWidget(self.tabla_historial)

            self.actualizar_historial()

        elif nombre == "Agrupaciones":

            descripcion = QLabel(
                "Agrupa los videojuegos según diferentes categorías "
                "y consulta cuántos registros pertenecen a cada una."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            # Selector de categoría
            etiqueta = QLabel("Selecciona una categoría:")
            layout.addWidget(etiqueta)

            self.selector_agrupaciones = QComboBox()
            self.selector_agrupaciones.addItems([
                "platform",
                "year",
                "genre",
                "publisher"
            ])
            self.selector_agrupaciones.setFixedHeight(40)

            layout.addWidget(self.selector_agrupaciones)

            # Información de resultados
            self.etiqueta_agrupaciones = QLabel()
            layout.addWidget(self.etiqueta_agrupaciones)

            # Tabla de agrupaciones
            self.tabla_agrupaciones = QTableWidget()
            self.tabla_agrupaciones.setColumnCount(2)

            self.tabla_agrupaciones.setHorizontalHeaderLabels([
                "Categoría",
                "Cantidad de videojuegos"
            ])

            self.tabla_agrupaciones.setEditTriggers(
                QTableWidget.NoEditTriggers
            )

            self.tabla_agrupaciones.setAlternatingRowColors(True)

            self.tabla_agrupaciones.horizontalHeader().setSectionResizeMode(
                QHeaderView.Stretch
            )

            layout.addWidget(self.tabla_agrupaciones)

            # Actualizar cuando cambie la categoría
            self.selector_agrupaciones.currentTextChanged.connect(
                self.actualizar_agrupaciones
            )

            self.actualizar_agrupaciones()

        elif nombre == "Comparaciones":

            descripcion = QLabel(
                "Compara el rendimiento de dos distribuidoras "
                "de videojuegos y analiza sus ventas."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            # Obtener lista de distribuidoras
            self.publishers_comparacion = listar_publishers(
                self.encabezado,
                self.datos
            )

            nombres_publishers = [
                publisher[0]
                for publisher in self.publishers_comparacion
            ]

            # Selectores
            etiqueta1 = QLabel("Primera distribuidora:")
            layout.addWidget(etiqueta1)

            self.selector_publisher1 = QComboBox()
            self.selector_publisher1.addItems(nombres_publishers)
            self.selector_publisher1.setFixedHeight(40)
            layout.addWidget(self.selector_publisher1)

            etiqueta2 = QLabel("Segunda distribuidora:")
            layout.addWidget(etiqueta2)

            self.selector_publisher2 = QComboBox()
            self.selector_publisher2.addItems(nombres_publishers)
            self.selector_publisher2.setFixedHeight(40)

            if len(nombres_publishers) > 1:
                self.selector_publisher2.setCurrentIndex(1)

            layout.addWidget(self.selector_publisher2)

            # Tabla de comparación
            self.tabla_comparaciones = QTableWidget()
            self.tabla_comparaciones.setColumnCount(3)

            self.tabla_comparaciones.setEditTriggers(
                QTableWidget.NoEditTriggers
            )

            self.tabla_comparaciones.setAlternatingRowColors(True)

            self.tabla_comparaciones.horizontalHeader().setSectionResizeMode(
                QHeaderView.Stretch
            )

            layout.addWidget(self.tabla_comparaciones)

            # Actualizar comparación
            self.selector_publisher1.currentTextChanged.connect(
                self.actualizar_comparaciones
            )

            self.selector_publisher2.currentTextChanged.connect(
                self.actualizar_comparaciones
            )

            self.actualizar_comparaciones()

        elif nombre == "Visualizaciones":

            descripcion = QLabel(
                "Explora gráficamente las ventas y la distribución "
                "de videojuegos."
            )
            descripcion.setStyleSheet("color: #64748B;")
            layout.addWidget(descripcion)

            # Crear figura de Matplotlib
            figura = Figure(figsize=(11, 9))
            canvas = FigureCanvas(figura)
            canvas.setMinimumHeight(700)

            # Primer gráfico: ventas por género
            ax1 = figura.add_subplot(2, 1, 1)

            datos_genero = ventas_por_genero(
                self.encabezado,
                self.datos
            )

            generos = [fila[0] for fila in datos_genero]
            ventas = [fila[1] for fila in datos_genero]

            ax1.bar(generos, ventas)

            ax1.set_title("Ventas globales por género")
            ax1.set_xlabel("Género")
            ax1.set_ylabel("Ventas (millones)")
            ax1.tick_params(axis="x", rotation=30)

            figura.tight_layout()

            # Segundo gráfico: videojuegos por plataforma
            ax2 = figura.add_subplot(2, 1, 2)

            datos_plataforma = cantidad_por_plataforma(
                self.encabezado,
                self.datos
            )

            plataformas = [fila[0] for fila in datos_plataforma]
            cantidades = [fila[1] for fila in datos_plataforma]

            ax2.pie(
                cantidades,
                labels=plataformas,
                autopct="%1.1f%%",
                startangle=90
            )

            ax2.set_title("Distribución de videojuegos por plataforma")

            figura.tight_layout()

            layout.addWidget(canvas)

        else:

            descripcion = QLabel(
                f"Aquí estará la sección de {nombre.lower()}."
            )
            descripcion.setStyleSheet(
                "color: #64748B; font-size: 14px;"
            )
            layout.addWidget(descripcion)

        layout.addStretch()

        return pagina

    def cambiar_pagina(self, indice):
        self.paginas.setCurrentIndex(indice)

        for i, boton in enumerate(self.botones):
            if i == indice:
                boton.setStyleSheet("""
                    QPushButton {
                        color: white;
                        background-color: #315B91;
                        text-align: left;
                        padding-left: 15px;
                        border-radius: 7px;
                        font-size: 14px;
                        font-weight: bold;
                    }
                """)
            else:
                boton.setStyleSheet("""
                    QPushButton {
                        color: #D1D9E5;
                        background-color: transparent;
                        text-align: left;
                        padding-left: 15px;
                        border-radius: 7px;
                        font-size: 14px;
                    }
                    QPushButton:hover {
                        background-color: #263B59;
                        color: white;
                    }
                """)
    
    def actualizar_estadisticas(self):

        campo = self.selector_estadisticas.currentText()

        # Calcular máximo, mínimo y promedio
        maximo, juegos_maximos = buscar_maximo(
            self.encabezado, self.datos, campo
        )

        minimo, juegos_minimos = buscar_minimo(
            self.encabezado, self.datos, campo
        )

        promedio = calcular_promedio(
            self.encabezado, self.datos, campo
        )

        # Formatear los resultados
        if maximo is None:
            self.resultado_estadisticas.setPlainText(
                "No hay datos válidos para esta variable."
            )
            return

        def formatear(valor):
            if campo == "year":
                return str(int(valor))
            return f"{valor:.2f}"

        texto = f"ESTADÍSTICAS: {campo.upper()}\n"
        texto += "=" * 45 + "\n\n"

        texto += f"VALOR MÁXIMO: {formatear(maximo)}\n"
        texto += f"VALOR MÍNIMO: {formatear(minimo)}\n"
        texto += f"PROMEDIO: {formatear(promedio)}\n\n"

        texto += "=" * 45 + "\n"
        texto += "VIDEOJUEGOS CON EL VALOR MÁXIMO\n\n"

        for nombre, valor in juegos_maximos[:10]:
            texto += f"- {nombre}: {valor}\n"

        if len(juegos_maximos) > 10:
            texto += (
                f"... y {len(juegos_maximos) - 10} videojuegos más.\n"
            )

        texto += "\nVIDEOJUEGOS CON EL VALOR MÍNIMO\n\n"

        for nombre, valor in juegos_minimos[:10]:
            texto += f"- {nombre}: {valor}\n"

        if len(juegos_minimos) > 10:
            texto += (
                f"... y {len(juegos_minimos) - 10} videojuegos más.\n"
            )

        self.resultado_estadisticas.setPlainText(texto)

    
    def filtrar_videojuegos(self, texto):
        texto = texto.lower().strip()

        if texto == "":
            self.videojuegos_filtrados = self.datos
        else:
            columna_nombre = self.encabezado.index("name")

            self.videojuegos_filtrados = [
                fila for fila in self.datos
                if texto in fila[columna_nombre].lower()
            ]

        self.pagina_actual = 0
        self.actualizar_tabla_videojuegos()


    def preparar_exportacion(self):
        pagina = self.paginas.currentIndex()

        # Videojuegos: dataset completo
        if pagina == 1:
            return self.encabezado, self.videojuegos_filtrados

        # Búsqueda: resultados encontrados
        elif pagina == 2:
            encabezado = self.encabezado
            datos = []

            for fila in range(self.tabla_busqueda.rowCount()):
                registro = []

                for columna in range(self.tabla_busqueda.columnCount()):
                    elemento = self.tabla_busqueda.item(fila, columna)

                    if elemento is not None:
                        registro.append(elemento.text())
                    else:
                        registro.append("")

                datos.append(registro)

            return encabezado, datos

        # Estadísticas
        elif pagina == 3:
            texto = self.resultado_estadisticas.toPlainText()
            filas = [[linea] for linea in texto.splitlines()]

            return ["Resultado estadístico"], filas

        # Agrupaciones
        elif pagina == 4:
            encabezado = [
                self.tabla_agrupaciones.horizontalHeaderItem(i).text()
                for i in range(self.tabla_agrupaciones.columnCount())
            ]

            datos = []

            for fila in range(self.tabla_agrupaciones.rowCount()):
                registro = [
                    self.tabla_agrupaciones.item(fila, columna).text()
                    for columna in range(self.tabla_agrupaciones.columnCount())
                ]
                datos.append(registro)

            return encabezado, datos

        # Comparaciones
        elif pagina == 5:
            encabezado = [
                self.tabla_comparaciones.horizontalHeaderItem(i).text()
                for i in range(self.tabla_comparaciones.columnCount())
            ]

            datos = []

            for fila in range(self.tabla_comparaciones.rowCount()):
                registro = [
                    self.tabla_comparaciones.item(fila, columna).text()
                    for columna in range(self.tabla_comparaciones.columnCount())
                ]
                datos.append(registro)

            return encabezado, datos

        return None, None
    
    def exportar_resultados(self):

        opciones = [
            "Base de datos completa",
            "Resultados de la sección actual"
        ]

        seleccion, aceptado = QInputDialog.getItem(
            self,
            "Exportar CSV",
            "¿Qué información deseas exportar?",
            opciones,
            0,
            False
        )

        if not aceptado:
            return

        if seleccion == "Base de datos completa":
            encabezado = self.encabezado
            datos = self.datos
        else:
            encabezado, datos = self.preparar_exportacion()

        if encabezado is None or not datos:
            QMessageBox.warning(
                self,
                "Sin resultados",
                "No hay información disponible para exportar."
            )
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar archivo CSV",
            "resultados.csv",
            "Archivos CSV (*.csv)"
        )

        if not ruta:
            return

        if not ruta.lower().endswith(".csv"):
            ruta += ".csv"

        try:
            exportar_csv(ruta, encabezado, datos)

            QMessageBox.information(
                self,
                "Exportación exitosa",
                f"Archivo guardado correctamente:\n{ruta}"
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error al exportar",
                str(error)
            )



    def actualizar_comparaciones(self):

        publisher1 = self.selector_publisher1.currentText()
        publisher2 = self.selector_publisher2.currentText()

        if not publisher1 or not publisher2:
            return

        # Calcular estadísticas de ambas empresas
        est1, est2 = comparar_publishers(
            self.encabezado,
            self.datos,
            publisher1,
            publisher2
        )

        # Convertir resultados a filas
        encabezado, filas = resultado_a_filas(est1, est2)

        # Actualizar tabla
        self.tabla_comparaciones.setColumnCount(len(encabezado))
        self.tabla_comparaciones.setHorizontalHeaderLabels(encabezado)
        self.tabla_comparaciones.setRowCount(len(filas))

        for fila_indice, fila in enumerate(filas):

            for columna_indice, valor in enumerate(fila):

                elemento = QTableWidgetItem(str(valor))

                self.tabla_comparaciones.setItem(
                    fila_indice,
                    columna_indice,
                    elemento
                )
    def actualizar_historial(self):

        registros = obtener_historial()

        self.tabla_historial.setRowCount(len(registros))

        for fila_indice, registro in enumerate(registros):

            for columna_indice, valor in enumerate(registro):

                elemento = QTableWidgetItem(valor)

                self.tabla_historial.setItem(
                    fila_indice,
                    columna_indice,
                    elemento
                )

    def actualizar_tabla_videojuegos(self):

        inicio = self.pagina_actual * self.registros_por_pagina
        fin = inicio + self.registros_por_pagina

        videojuegos = self.videojuegos_filtrados[inicio:fin]

        self.tabla_videojuegos.setUpdatesEnabled(False)
        self.tabla_videojuegos.setRowCount(len(videojuegos))

        for fila_indice, videojuego in enumerate(videojuegos):

            for columna_indice, valor in enumerate(videojuego):

                elemento = QTableWidgetItem(valor)

                self.tabla_videojuegos.setItem(
                    fila_indice,
                    columna_indice,
                    elemento
                )

        self.tabla_videojuegos.resizeColumnsToContents()
        self.tabla_videojuegos.setUpdatesEnabled(True)

        total = len(self.videojuegos_filtrados)

        paginas = max(
            1,
            (total + self.registros_por_pagina - 1)
            // self.registros_por_pagina
        )

        self.etiqueta_pagina.setText(
            f"Página {self.pagina_actual + 1} de {paginas}"
            f" | {total:,} resultados"
        )

        self.boton_anterior.setEnabled(self.pagina_actual > 0)

        self.boton_siguiente.setEnabled(
            self.pagina_actual < paginas - 1
        )


    def pagina_anterior(self):

        if self.pagina_actual > 0:
            self.pagina_actual -= 1
            self.actualizar_tabla_videojuegos()


    def pagina_siguiente(self):

        total_paginas = (
            len(self.videojuegos_filtrados)
            + self.registros_por_pagina - 1
        ) // self.registros_por_pagina

        if self.pagina_actual < total_paginas - 1:
            self.pagina_actual += 1
            self.actualizar_tabla_videojuegos()



if __name__ == "__main__":

    app = QApplication(sys.argv)

    ventana = DataLabHub()
    ventana.show()

    sys.exit(app.exec_())
