def solicitar_datos():
    nombre = input("Nombre de la mascota: ").strip()
    especie = input("Especie: ").strip()
    while True:
        try:
            edad = int(input("Edad (años): "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese un número entero válido.")
    return nombre, especie, edad


def registrar_mascota():
    print("\n--- Registro de mascota ---")
    nombre, especie, edad = solicitar_datos()
    return {"nombre": nombre, "especie": especie, "edad": edad}


def mostrar_mascota(mascota):
    print("\n--- Información de la mascota ---")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")


def main():
    mascotas = []
    while True:
        try:
            cantidad = int(input("¿Cuántas mascotas desea registrar? "))
            if cantidad > 0:
                break
            print("Ingrese un número mayor que cero.")
        except ValueError:
            print("Ingrese un número entero válido.")

    for _ in range(cantidad):
        mascotas.append(registrar_mascota())

    for mascota in mascotas:
        mostrar_mascota(mascota)


if __name__ == "__main__":
    main()
