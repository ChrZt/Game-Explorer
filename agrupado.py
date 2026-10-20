from datos import cargar_datos
def agrupar_por_categoria(datos, categoria, encabezado):
    col=encabezado.index(categoria)
    grupos=[]
    grupos_unicos=[]
    for fila in datos:
        valor=fila[col]
        grupos.append(valor)
    for grupo in grupos:
        if grupo not in grupos_unicos:
            grupos_unicos.append(grupo)
    for i in range(len(grupos_unicos)):
        grupos_unicos[i]=[grupos_unicos[i],grupos.count(grupos_unicos[i])]
    grupos_final=sorted(grupos_unicos, key=lambda x: x[1], reverse=True)
    return grupos_final



