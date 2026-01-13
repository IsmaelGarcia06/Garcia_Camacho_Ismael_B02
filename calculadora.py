def sumar(a, b):
    """Devuelve la suma de dos números."""
    return a + b


def restar(a, b):
    """Devuelve la resta de dos números."""
    return a - b


def multiplicar(a, b):
    """Devuelve la multiplicación de dos números."""
    return a * b


def dividir(a, b):
    """
    Devuelve la división de dos números.
    Controla que el divisor no sea cero.
    """
    if b == 0:
        return "Error: No se puede dividir entre cero."
    return a / b


if __name__ == "__main__":
    num1 = float(input("Introduce el primer número: "))
    num2 = float(input("Introduce el segundo número: "))

    print(f"Suma: {sumar(num1, num2)}")
    print(f"Resta: {restar(num1, num2)}")
    print(f"Multiplicación: {multiplicar(num1, num2)}")
    print(f"División: {dividir(num1, num2)}")