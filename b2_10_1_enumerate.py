"""
Este programa recorre una lista de nombres utilizando la función enumerate().
Muestra el índice junto a cada nombre y posteriormente convierte el objeto
enumerable en una lista de tuplas para visualizar su estructura interna.
"""

def demostrar_enumerate():
    nombres = ["Ana", "Luis", "Marta", "Carlos"]

    for indice, nombre in enumerate(nombres):
        print(f"{indice} {nombre}")

    lista_tuplas = list(enumerate(nombres))
    print(lista_tuplas)


if __name__ == "__main__":
    demostrar_enumerate()