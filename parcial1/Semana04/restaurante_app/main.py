from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Se crea el restaurante y se preparan algunos objetos de ejemplo.
    restaurante = Restaurante("Sabores de Casa")
    producto1 = Producto("Locro de papa", "Plato", 3.50)
    producto2 = Producto("Jugo de naranjilla", "Bebida", 1.75)
    cliente1 = Cliente("María López", "0991234567")
    cliente2 = Cliente("Carlos Pérez", "0987654321")

    # El servicio registra los objetos y muestra la información almacenada.
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)
    restaurante.mostrar_informacion()


if __name__ == "__main__":
    main()
