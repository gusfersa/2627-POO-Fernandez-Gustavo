# Semana 2 · Mi primer modelo orientado a objetos en Python

Taller práctico de la asignatura **Programación Orientada a Objetos** (Universidad Estatal Amazónica), correspondiente a la Semana 2 del Parcial 1.

## Objetivo

Aplicar los conceptos básicos de clases y objetos mediante un programa sencillo en Python que represente un objeto del mundo real.

## Contenido

El programa modela un **automóvil** mediante la clase `Automovil`, definida en [automovil.py](./automovil.py).

- **Atributos:** `marca`, `modelo`, `anio`, `kilometraje` y `combustible`.
- **Métodos:**
  - `conducir(kilometros)`: recorre una distancia si hay combustible suficiente (consumo de 12 km por litro).
  - `repostar(litros)`: carga combustible.
  - `mostrar_info()`: muestra el estado del vehículo.
- **Objetos:** `auto1` (Toyota Corolla) y `auto2` (Mazda CX-5), creados a partir de la misma clase.

## Ejecución

Desde la raíz del repositorio:

```bash
python3 "parcial 1/semana 2/automovil.py"
```

Salida esperada:

```text
Toyota Corolla (2020) | Kilometraje: 35000 km | Combustible: 40.00 L
Toyota Corolla recorrió 120 km.
Toyota Corolla (2020) | Kilometraje: 35120 km | Combustible: 30.00 L
Se cargaron 10 litros. Combustible actual: 65.00 L.
Mazda CX-5 recorrió 200 km.
Mazda CX-5 (2023) | Kilometraje: 12200 km | Combustible: 48.33 L
```

## Requisitos

- Python 3.8 o superior.
- Visual Studio Code u otro IDE compatible con Python.
