# contador.py

contador = 0


def incrementar():
    """Suma 1 a la variable global contador."""
    global contador
    contador += 1


def decrementar():
    """Resta 1 a la variable global contador."""
    global contador
    contador -= 1


def mostrar_contador():
    """Imprime el valor actual de la variable global contador."""
    print(f"Valor actual del contador: {contador}")


if __name__ == "__main__":
    """Ejemplo de uso de las funciones de contador."""
    incrementar()
    incrementar()
    decrementar()
    mostrar_contador()