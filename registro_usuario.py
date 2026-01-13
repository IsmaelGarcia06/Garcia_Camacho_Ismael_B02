def registrar_usuario(nombre, edad, ciudad="Madrid"):
    """
    Imprime los datos de registro de un usuario.

    Args:
        nombre (str): El nombre completo del usuario.
        edad (int): La edad del usuario.
        ciudad (str, opcional): La ciudad de residencia. Por defecto es "Madrid".
    """

    print(f"Usuario: {nombre}, Edad: {edad}, Ciudad: {ciudad}")


if __name__ == "__main__":
    registrar_usuario("Ana García", 25, "Barcelona")

    registrar_usuario("Carlos Ruiz", 30)

    registrar_usuario(edad=42, nombre="Lucía Fernández", ciudad="Sevilla")