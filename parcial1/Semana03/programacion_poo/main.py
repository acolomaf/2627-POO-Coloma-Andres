from mascota import Mascota


def main():
    # Se crean dos objetos de la clase Mascota.
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Se ejecutan los métodos de cada objeto.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()
