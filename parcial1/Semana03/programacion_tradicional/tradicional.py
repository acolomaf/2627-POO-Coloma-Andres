def registrar_mascota():
    """Solicita por teclado los datos de una mascota y los muestra."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = input("Ingrese la edad de la mascota en años: ")

    mostrar_informacion(nombre, especie, edad)


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


if __name__ == "__main__":
    registrar_mascota()
