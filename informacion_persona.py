"""
Este programa define una tupla con información personal (nombre, edad, ciudad),
realiza el desempaquetado de la misma en variables independientes y
muestra el contenido de dichas variables por pantalla.
"""

def ejecutar_programa():
    persona = ("Juan", 30, "Madrid")

    nombre, edad, ciudad = persona

    print(f"Nombre: {nombre}")
    print(f"Edad: {edad}")
    print(f"Ciudad: {ciudad}")


if __name__ == "__main__":
    ejecutar_programa()