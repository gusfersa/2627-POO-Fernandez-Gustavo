# Semana 3 · Programación Tradicional vs. Programación Orientada a Objetos

Tarea de la asignatura **Programación Orientada a Objetos** (Universidad Estatal Amazónica), correspondiente a la Semana 3 del Parcial 1.

## Objetivo

Comparar dos formas de organizar una solución en Python resolviendo el mismo problema: registrar y mostrar la información básica de una mascota (**nombre**, **especie** y **edad**).

## Contenido

### Programa 1 · Programación Tradicional

Carpeta [programacion_tradicional/](./programacion_tradicional/).

- Usa variables y funciones, sin clases ni objetos.
- Solicita los datos por teclado y valida la edad.
- Cada mascota se representa con un diccionario.
- Archivo: [tradicional.py](./programacion_tradicional/tradicional.py).

### Programa 2 · Programación Orientada a Objetos

Carpeta [programacion_poo/](./programacion_poo/).

- [mascota.py](./programacion_poo/mascota.py): clase `Mascota` con atributos `nombre`, `especie` y `edad`, y los métodos:
  - `mostrar_informacion()`: muestra los datos de la mascota.
  - `hacer_sonido()`: muestra el sonido según la especie (perro, gato, vaca, pato); para otras especies muestra `...`.
- [main.py](./programacion_poo/main.py): crea tres objetos de `Mascota` y ejecuta sus métodos.

## Ejecución

Desde la carpeta `parcial 1/semana 3/`:

```bash
python3 programacion_tradicional/tradicional.py
python3 programacion_poo/main.py
```

Salida esperada de `main.py`:

```text
--- Información de la mascota ---
Nombre : Luna
Especie: Perro
Edad   : 3 años
Luna dice: Guau
...
```

## Estructura

```text
semana 3/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

## Requisitos

- Python 3.8 o superior.
- Visual Studio Code u otro IDE compatible con Python.
