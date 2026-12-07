# Juego del Ahorcado

Juego de consola desarrollado en **Python** como proyecto de la materia Desarrollo de Software.
El jugador debe adivinar una palabra letra por letra antes de agotar los 6 errores permitidos.

## Funcionalidades

- Selección de **categoría**: programación, animales o frutas
- Tres niveles de **dificultad** (fácil, medio y difícil); en fácil se regala la primera letra como pista
- Elección aleatoria de la palabra
- Validación de las letras ingresadas (una sola letra, sin repetir)
- Dibujo del ahorcado que avanza con cada error
- **Marcador** de partidas ganadas y perdidas
- Opción de jugar varias partidas seguidas

## Requisitos

- Python 3.8 o superior

## Cómo ejecutarlo

1. Descarga o clona este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta:

```bash
python src/ahorcado.py
```

(En algunos sistemas el comando es `python3 src/ahorcado.py`).

## Estructura del proyecto

```
ahorcado/
├── README.md
├── .gitignore
├── docs/
│   └── diagramas/        # Diagramas de flujo del programa
└── src/
    └── ahorcado.py       # Código del juego
```

## Diagramas de flujo

**1. Programa principal**

![Programa principal](docs/diagramas/flujo-principal.png)

**2. Una partida**

![Una partida](docs/diagramas/flujo-partida.png)

**3. Validación de la letra**

![Validar letra](docs/diagramas/flujo-validar-letra.png)

## Herramientas utilizadas

- Lenguaje: Python
- Control de versiones: Git y GitHub
- Diagramas: Graphviz

## Autor

Marcos Rosales — Materia: Desarrollo de Software
