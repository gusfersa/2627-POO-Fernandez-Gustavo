from mascota import Mascota


def main():
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 5)
    mascota3 = Mascota("Pepe", "Loro", 2)
    mascota4 = Mascota("Tito", "Dragon", 1)

    for mascota in (mascota1, mascota2, mascota3, mascota4):
        print("\n--- Información de la mascota ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
