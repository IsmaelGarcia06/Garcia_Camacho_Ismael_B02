"""
Este programa genera un reporte académico detallado utilizando enumerate() y zip().
Combina múltiples listas de calificaciones, calcula el promedio por estudiante,
determina su estado académico y muestra los resultados con un índice incremental
que comienza en 1.
"""

def generar_reporte_avanzado():
    estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
    notas_matematicas = [8, 7, 9, 6]
    notas_fisica = [9, 6, 10, 7]
    notas_quimica = [7, 8, 9, 5]

    for i, (nombre, n_mat, n_fis, n_qui) in enumerate(zip(estudiantes, notas_matematicas, notas_fisica, notas_quimica), start=1):
        promedio = (n_mat + n_fis + n_qui) / 3

        if promedio >= 6.5:
            estado = "Aprobado"
        elif promedio >= 5:
            estado = "En recuperación"
        else:
            estado = "Reprobado"

        print(f"{i} {nombre} - Matemáticas: {n_mat}, Física: {n_fis}, "
              f"Química: {n_qui}, Promedio: {round(promedio, 2)}, Estado: {estado}")


if __name__ == "__main__":
    generar_reporte_avanzado()