"""
Este programa realiza un análisis de una serie de números enteros.
Utiliza comprensiones de listas para generar nuevas listas basadas en
cuadrados, números pares y valores mayores a 10, además de crear
un diccionario de dobles mediante comprensión de diccionarios.
"""

def analizar_numeros():
    numeros = list(range(1, 21))

    cuadrados = [n**2 for n in numeros]
    pares = [n for n in numeros if n % 2 == 0]
    mayores_diez = [n for n in numeros if n > 10]

    dobles = {n: n * 2 for n in numeros}

    print(f"Lista original: {numeros}")
    print(f"Cuadrados: {cuadrados}")
    print(f"Números pares: {pares}")
    print(f"Mayores que 10: {mayores_diez}")
    print(f"Diccionario de dobles: {dobles}")


if __name__ == "__main__":
    analizar_numeros()