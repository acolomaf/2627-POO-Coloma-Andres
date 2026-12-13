class Mascota:
    """Representa una mascota con sus datos básicos."""

    def __init__(self, nombre, especie, edad):
        # Cada objeto guarda los datos de una mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra de forma organizada los datos de la mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Indica que la mascota hace un sonido."""
        print(f"{self.nombre} ({self.especie}) hace un sonido.")
