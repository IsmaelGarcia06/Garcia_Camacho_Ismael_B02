"""
Este programa combina tres listas paralelas (nombres y notas de dos materias)
utilizando la función zip() para iterar sobre ellas simultáneamente y
mostrar los resultados de forma estructurada.
"""

def mostrar_notas():
    nombres = ["Ana", "Luis", "Marta"]
    notas_matematicas = [8, 7, 9]
    notas_fisica = [9, 6, 10]

    for nombre, nota_m, nota_f in zip(nombres, notas_matematicas, notas_fisica):
        print(f"{nombre} - Matemáticas: {nota_m}, Física: {nota_f}")


if __name__ == "__main__":
    mostrar_notas()