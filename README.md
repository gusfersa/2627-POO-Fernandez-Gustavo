# Programación Orientada a Objetos (POO) · Repositorio de prácticas

Repositorio de trabajo de la asignatura **Programación Orientada a Objetos**, dictada en la **Universidad Estatal Amazónica (UEA)** por **Gustavo Fernández**.

Aquí se organizan los talleres, tareas y avances del curso, desarrollados en **Python** con Visual Studio Code.

## Datos de la asignatura

| Campo | Detalle |
|---|---|
| Asignatura | Programación Orientada a Objetos (POO) |
| Institución | Universidad Estatal Amazónica (UEA) |
| Docente | Gustavo Fernández |
| Periodo | 2627 |
| Lenguaje | Python 3 |
| Entorno recomendado | Visual Studio Code |

## Contenido del repositorio

```text
.
├── README.md
└── parcial 1/
    └── semana 2/
        └── automovil.py   # Taller: primera clase y objetos (Semana 2)
```

| Carpeta | Descripción |
|---|---|
| `parcial 1/` | Actividades correspondientes al primer parcial. |
| `parcial 1/semana 2/` | Taller práctico *Mi primer modelo orientado a objetos en Python*. |

## Contenido de la Semana 2

Taller práctico sobre los conceptos básicos de clases y objetos:

- **Clase:** `Automovil`, que modela un objeto del mundo real.
- **Atributos:** `marca`, `modelo`, `anio`, `kilometraje` y `combustible`.
- **Métodos:** `conducir()`, `repostar()` y `mostrar_info()`.
- **Objetos:** creación de instancias independientes (`auto1`, `auto2`).

## Requisitos

- Python 3.8 o superior.
- Visual Studio Code (opcional, cualquier IDE compatible con Python sirve).

## Ejecución

Desde la raíz del repositorio:

```bash
python3 "parcial 1/semana 2/automovil.py"
```

Salida esperada (resumen):

```text
Toyota Corolla (2020) | Kilometraje: 35000 km | Combustible: 40.00 L
Toyota Corolla recorrió 120 km.
Toyota Corolla (2020) | Kilometraje: 35120 km | Combustible: 30.00 L
Se cargaron 10 litros. Combustible actual: 65.00 L.
Mazda CX-5 recorrió 200 km.
Mazda CX-5 (2023) | Kilometraje: 12200 km | Combustible: 48.33 L
```

## Convenciones

- Nombres de clases en `PascalCase`; atributos, métodos y variables en `snake_case`.
- Nombres descriptivos en español.
- Cada archivo de ejercicio se ubica dentro de la carpeta de su parcial y semana.

## Autor

**Gustavo Fernández** · Docente de Programación Orientada a Objetos · Universidad Estatal Amazónica (UEA)