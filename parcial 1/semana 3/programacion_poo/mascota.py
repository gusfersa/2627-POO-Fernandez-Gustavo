class Mascota:
    """Representa una mascota con su nombre, especie y edad."""

    SONIDOS = {
        "perro": "Guau",
        "gato": "Miau",
        "vaca": "Muu",
        "pato": "Cuac",
        "loro": "Hola",
        "dragon": "Grrr"
    }

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        sonido = self.SONIDOS.get(self.especie.lower(), "...")
        print(f"{self.nombre} dice: {sonido}")
