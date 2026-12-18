class Cliente:
    """Representa a una persona que visita el restaurante."""

    def __init__(self, nombre, telefono):
        # Se guardan los datos básicos de contacto del cliente.
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        return f"{self.nombre} - Teléfono: {self.telefono}"
