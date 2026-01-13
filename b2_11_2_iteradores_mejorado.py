"""
Este programa procesa un diccionario de estudiantes y sus notas utilizando
un iterador manual. Implementa un bucle while con control de excepciones
StopIteration para recorrer los datos, calcular promedios y determinar
el estado académico de cada alumno.
"""

def procesar_estudiantes():
    estudiantes = {
        "Ana": [8, 7, 9],
        "Luis": [7, 6, 8],
        "Marta": [9, 10, 9],
        "Carlos": [6, 7, 5],
        "Laura": [10, 9, 10]
    }

    iterador_estudiantes = iter(estudiantes)

    while True:
        try:
            nombre = next(iterador_estudiantes)
            notas = estudiantes[nombre]

            promedio = sum(notas) / len(notas)

            if promedio >= 6.5:
                estado = "Aprobado"
            elif promedio >= 5:
                estado = "En recuperación"
            else:
                estado = "Reprobado"

            print(f"{nombre} - Notas: {notas}, Promedio: {round(promedio, 2)}, Estado: {estado}")

        except StopIteration:
            break


if __name__ == "__main__":
    procesar_estudiantes()