"""
Este programa gestiona una lista de compras.
Permite al usuario añadir 5 productos, eliminar uno específico
y visualizar la lista final ordenada alfabéticamente.
"""

def gestionar_compras():
    compras = []

    for i in range(5):
        producto = input(f"Introduce el producto {i + 1}: ")
        compras.append(producto)

    print(f"\nLista completa: {compras}")

    producto_eliminar = input("\nIntroduce el nombre del producto a eliminar: ")

    if producto_eliminar in compras:
        compras.remove(producto_eliminar)
        print(f"'{producto_eliminar}' ha sido eliminado.")
    else:
        print("El producto no se encuentra en la lista.")

    compras.sort()
    print(f"Lista ordenada alfabéticamente: {compras}")


if __name__ == "__main__":
    gestionar_compras()