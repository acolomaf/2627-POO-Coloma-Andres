class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_informacion(self):
        """Imprime las listas del restaurante de forma organizada."""
        print(f"=== {self.nombre} ===")

        print("\nProductos disponibles:")
        for producto in self.productos:
            print(f"- {producto}")

        print("\nClientes registrados:")
        for cliente in self.clientes:
            print(f"- {cliente}")
