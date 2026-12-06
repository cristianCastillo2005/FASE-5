#Nombre: Cristian Alexander Barreto Castillo
#Programa: Ingenieria Electronica
# Crea una matriz de 4 filas (recursos) y 6 columnas: [Nombre, Lun, Mar, Mié, Jue, Vie].
matriz_horas = [
    ["Ana", 8, 24, 9, 8, 8],
    ["Luis", 8, 8, 8, 8, 8],
    ["Sofía", 10, 9, 8, 9, 8],
    ["Carlos", 7.5, 8, 8, 8.5, 8]
]


# Define la función que recibe la matriz y devuelve una lista con los resultados procesados.
def procesar_horas_semanales(matriz):
    # Inicializa una lista vacía para almacenar los resúmenes de cada recurso.
    reporte = []

    # Recorre cada fila (recurso) dentro de la matriz.
    for fila in matriz:
        # Extrae el nombre del recurso ubicado en la primera posición (índice 0).
        nombre = fila[0]
        # Extrae las horas de lunes a viernes (índices 1 al 5) y suma sus valores numéricos.
        total_horas = sum(fila[1:])

        # Evalúa si el total de horas semanales supera el umbral de 40 horas.
        if total_horas > 40:
            # Asigna la etiqueta "Sobretiempo" si el total es mayor a 40.
            clasificacion = "Sobretiempo"
        else:
            # Asigna la etiqueta "Horario estándar" si no excede las 40 horas.
            clasificacion = "Horario estándar"

        # Agrega una tupla con nombre, total de horas y clasificación a la lista de reporte.
        reporte.append((nombre, total_horas, clasificacion))

    # Retorna la lista completa con los resultados de todos los recursos.
    return reporte


# Llama a la función pasando matriz_horas y guarda el resultado en una variable.
resultados = procesar_horas_semanales(matriz_horas)

# Imprime el título de la salida en consola.
print("Resumen semanal de horas por recurso:")
# Recorre cada elemento de resultados desempaquetando nombre, total y clasificación.
for nombre, total, clasificacion in resultados:
    # Muestra en pantalla el nombre, el total de horas (con hasta 2 decimales) y la clasificación.
    print(f"- {nombre}: {total:g} horas | Jornada: {clasificacion}")