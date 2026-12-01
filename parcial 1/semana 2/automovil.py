class Automovil:
    """Representa un automóvil con sus datos básicos y su estado de uso."""

    def __init__(self, marca, modelo, anio, kilometraje=0, combustible=0.0):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.kilometraje = kilometraje
        self.combustible = combustible

    def conducir(self, kilometros):
        if kilometros <= 0:
            print(f"No se puede conducir una distancia de {kilometros} km.")
            return
        if kilometros > self.combustible * 12:
            print(f"Combustible insuficiente para recorrer {kilometros} km.")
            return
        self.kilometraje += kilometros
        self.combustible -= kilometros / 12
        print(f"{self.marca} {self.modelo} recorrió {kilometros} km.")

    def repostar(self, litros):
        self.combustible += litros
        print(f"Se cargaron {litros} litros. Combustible actual: {self.combustible:.2f} L.")

    def mostrar_info(self):
        print(
            f"{self.marca} {self.modelo} ({self.anio}) | "
            f"Kilometraje: {self.kilometraje} km | "
            f"Combustible: {self.combustible:.2f} L"
        )


if __name__ == "__main__":
    auto1 = Automovil("Toyota", "Corolla", 2020, 35000, 40.0)
    auto2 = Automovil("Mazda", "CX-5", 2023, 12000, 55.0)

    auto1.mostrar_info()
    auto1.conducir(120)
    auto1.mostrar_info()

    auto2.repostar(10)
    auto2.conducir(200)
    auto2.mostrar_info()
