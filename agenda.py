"""
Este programa gestiona una agenda telefónica mediante un diccionario.
Permite registrar tres contactos, visualizar la lista completa y
realizar búsquedas individuales por nombre de usuario.
"""

def gestionar_agenda():
    agenda = {}

    for i in range(3):
        nombre = input(f"Introduce el nombre del contacto {i + 1}: ")
        telefono = input(f"Introduce el teléfono de {nombre}: ")
        agenda[nombre] = telefono

    print("\n--- Agenda Completa ---")
    for nombre, telefono in agenda.items():
        print(f"Nombre: {nombre} | Teléfono: {telefono}")

    print("\n--- Buscador de Contactos ---")
    busqueda = input("Introduce el nombre a buscar: ")

    if busqueda in agenda:
        print(f"Teléfono de {busqueda}: {agenda[busqueda]}")
    else:
        print("Contacto no encontrado")


if __name__ == "__main__":
    gestionar_agenda()