# 🎲 Dados al 21 — Proyecto integrador

**El impacto de las nuevas tecnologías en la sociedad: un juego que enseña a decidir con probabilidad**

Juego de consola en Python donde compites contra el computador lanzando dados para acercarte a **21 sin pasarte**. Antes de cada decisión el juego te muestra el **riesgo de pasarte**, y al salir te enseña el **historial de partidas con tu porcentaje de victorias**.

| | |
|---|---|
| **Nombre del proyecto** | Dados al 21 |
| **Integrantes** | Abraham Isaac Marín Rodríguez |
| **Materia** | Lógica de Programación (1-SOF-1A) – UIDE |
| **Docente** | Lilian Marlene Aman Ramos |
| **Fecha** | 13 de diciembre de 2026 |

## Objetivo del sistema

Hacer un juego de dados que, además de entretener, muestre la probabilidad real de perder en cada decisión y el resultado de todas las partidas, para que el jugador vea con números cómo funciona el azar.

## Funcionalidades

| Funcionalidad | Función del código | Qué se usa |
|---|---|---|
| Menú: Jugar, Instrucciones, Salir | `menu()` | `while` + `if/elif` |
| Ver instrucciones | `mostrarInstrucciones()` | `print()` |
| Lanzar un dado (1 a 6) | `lanzarDado()` | `random.randint` |
| Sumar los dados | `sumar()` | `for` + acumulador |
| Lanzar otro dado (L) o plantarse (P) | `jugarPartida()` | `while` + lista con `append()` |
| Validar lo que escribe el usuario | `pedirOpcion()` | `while` + `in` |
| Riesgo de pasarse antes de decidir | `riesgoDePasarse()` | `for` + `if` |
| Turno del computador hasta 17 | `turnoComputador()` | `while` |
| Decidir quién gana | `quienGana()` | `if/elif/else` |
| Marcador de la sesión | `menu()` | **diccionario** |
| Historial y % de victorias | `mostrarHistorial()` | **lista de tuplas** + `for` |

## Cómo ejecutarlo

Solo necesitas Python 3 (en PC o en Pydroid en el celular). Es **un solo archivo**:

```
python dados21.py
```

Para correr las pruebas:

```
python pruebas.py
```

## Archivos

```
dados21/
├── dados21.py      ← el juego completo
├── pruebas.py      ← 8 pruebas con assert
├── README.md
└── diagramas/
    ├── casos_uso.png
    ├── flujo_general.png
    ├── flujo_partida.png
    └── arquitectura.png
```

## Diagramas

![Casos de uso](diagramas/casos_uso.png)

![Flujo general](diagramas/flujo_general.png)

![Flujo de la partida](diagramas/flujo_partida.png)

![Arquitectura](diagramas/arquitectura.png)

## Evolución del proyecto

- **Autónomo 1:** elegí el programa e hice los diagramas de casos de uso y arquitectura.
- **Autónomo 2:** programé la primera versión del juego.
- **Proyecto final:** lo simplifiqué en un solo archivo con funciones, y agregué el marcador (diccionario) y el historial (lista de tuplas) de la unidad 4.

## Impacto en la sociedad

Las apuestas en línea están en cualquier celular. Este juego usa la tecnología al revés: no esconde el riesgo, lo muestra en cada jugada, y no usa dinero.

## Limitaciones

- Funciona solo en consola.
- El historial se borra al cerrar el programa.
- El computador siempre se planta en 17.
- Si cierras el programa con Ctrl+C, muestra un error.
