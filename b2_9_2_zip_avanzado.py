"""
Este programa procesa las calificaciones de estudiantes en múltiples materias.
Utiliza zip() para combinar listas de datos, calcula promedios, determina
el estado académico y almacena la información en un diccionario anidado
para generar un reporte final detallado.
"""

def generar_reporte_estudiantes():
    estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
    notas_matematicas = [8, 7, 9, 6]
    notas_fisica = [9, 6, 10, 7]
    notas_quimica = [7, 8, 9, 5]

    resultado_final = {}

    for nombre, n_mat, n_fis, n_qui in zip(estudiantes, notas_matematicas, notas_fisica, notas_quimica):
        promedio = (n_mat + n_fis + n_qui) / 3

        if promedio >= 6.5:
            estado = "Aprobado"
        elif promedio >= 5:
            estado = "En recuperación"
        else:
            estado = "Reprobado"

        resultado_final[nombre] = {
            "Matemáticas": n_mat,
            "Física": n_fis,
            "Química": n_qui,
            "Promedio": round(promedio, 2),
            "Estado": estado
        }

    for nombre in estudiantes:
        datos = resultado_final[nombre]
        print(f"{nombre} - Matemáticas: {datos['Matemáticas']}, "
              f"Física: {datos['Física']}, Química: {datos['Química']}, "
              f"Promedio: {datos['Promedio']}, Estado: {datos['Estado']}")


if __name__ == "__main__":
    generar_reporte_estudiantes()