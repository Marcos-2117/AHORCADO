# CiberAhorcado

**Aprende seguridad digital jugando.** Juego del ahorcado en Python con vocabulario de tecnología y ciberseguridad.

## Información del proyecto

| | |
|---|---|
| **Nombre del proyecto** | CiberAhorcado |
| **Integrantes** | Marcos Rosales |
| **Materia** | Desarrollo de Software, Universidad Internacional del Ecuador (UIDE) |
| **Proyecto** | El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas |
| **Fecha** | Diciembre de 2026 |

## Objetivo del sistema

Desarrollar un juego del ahorcado en Python que permita aprender vocabulario de tecnología y ciberseguridad de forma divertida, como una pequeña herramienta de alfabetización digital. Cada partida termina con la definición de la palabra, y los resultados se guardan para analizar qué términos cuestan más.

## Funcionalidades

- **Menú principal** con tres opciones: jugar, ver estadísticas y salir.
- **Tres categorías** de palabras: seguridad, redes y programación.
- **Tres niveles de dificultad:** en el nivel fácil se regala la primera letra como pista.
- **Partida con dibujo del ahorcado:** hasta 6 errores, validación de letras repetidas y entradas inválidas.
- **Parte educativa:** al terminar cada partida se muestra el significado de la palabra.
- **Marcador de la sesión** con partidas ganadas y perdidas.
- **Estadísticas guardadas en un archivo CSV:** porcentaje de aciertos por categoría, dificultad y jugador, y palabras más falladas.

## Estructura del proyecto

```
AHORCADO/
├── src/
│   ├── main.py            # Menú principal y marcador
│   ├── juego.py           # Lógica de una partida
│   ├── datos.py           # Palabras, definiciones y dibujos
│   └── estadisticas.py    # Guardado y análisis de resultados (CSV)
├── docs/
│   ├── diagramas.md       # Casos de uso, flujo y arquitectura
│   └── diagramas/
│       ├── flujo-principal.png
│       ├── flujo-partida.png
│       └── flujo-validar-letra.png
└── README.md
```

## Cómo ejecutarlo

Necesitas tener instalado Python 3.

```bash
python src/main.py
```

Los resultados de cada partida se guardan automáticamente en `estadisticas.csv`, que se crea dentro de la carpeta `src` la primera vez que se juega.

## Diagramas

Los diagramas de casos de uso, flujo de una partida y arquitectura están en [`docs/diagramas.md`](docs/diagramas.md). Además, los diagramas de flujo del programa principal, de una partida y de la validación de letras están como imágenes en la carpeta [`docs/diagramas`](docs/diagramas).

## Conceptos aplicados

Condicionales, bucles `for` y `while`, funciones, diccionarios y listas, manejo de archivos CSV y organización del código en módulos.
