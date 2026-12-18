class Automovil:
    def __init__(self, marca, modelo, velocidad=0):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad

    def acelerar(self, incremento):
        self.velocidad += incremento
        print(
            f"El {self.marca} {self.modelo} acelero "
            f"a {self.velocidad} km/h."
        )

    def mostrar_informacion(self):
        print(
            f"Automovil: {self.marca} {self.modelo} "
            f"- Velocidad: {self.velocidad} km/h"
        )


if __name__ == "__main__":
    automovil1 = Automovil("Toyota", "Corolla")
    automovil2 = Automovil("Chevrolet", "Spark", 10)

    automovil1.mostrar_informacion()
    automovil1.acelerar(30)

    automovil2.mostrar_informacion()
    automovil2.acelerar(20)
