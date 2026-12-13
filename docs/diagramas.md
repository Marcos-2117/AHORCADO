# Diagramas de CiberAhorcado

Los diagramas están escritos en Mermaid, que GitHub muestra como imágenes automáticamente.

## 1. Diagrama de casos de uso

```mermaid
flowchart LR
    J(["Jugador"])
    subgraph Sistema["CiberAhorcado"]
        U1(["Ingresar nombre o apodo"])
        U2(["Elegir categoría y dificultad"])
        U3(["Jugar una partida"])
        U4(["Aprender la definición de la palabra"])
        U5(["Ver estadísticas"])
    end
    J --> U1
    J --> U2
    J --> U3
    J --> U5
    U3 -. incluye .-> U4
```

## 2. Diagrama de flujo de una partida

```mermaid
flowchart TD
    A(["Inicio de la partida"]) --> B["Elegir palabra al azar<br/>según categoría y dificultad"]
    B --> C{"¿Dificultad fácil?"}
    C -- Sí --> D["Regalar la primera letra"]
    C -- No --> E["Mostrar dibujo, palabra y letras usadas"]
    D --> E
    E --> F["Pedir una letra y validarla"]
    F --> G{"¿La letra está en la palabra?"}
    G -- Sí --> H["Agregar a letras adivinadas"]
    G -- No --> I["Sumar un error"]
    H --> J{"¿Palabra completa?"}
    J -- Sí --> K["Ganó la partida"]
    J -- No --> L{"¿Errores menores que 6?"}
    I --> L
    L -- Sí --> E
    L -- No --> M["Perdió la partida"]
    K --> N["Mostrar la definición de la palabra"]
    M --> N
    N --> O["Guardar resultado en estadisticas.csv"]
    O --> P(["Fin de la partida"])
```

## 3. Diagrama de arquitectura

```mermaid
flowchart TD
    M["main.py<br/>Menú y marcador"] --> J["juego.py<br/>Lógica de una partida"]
    M --> E["estadisticas.py<br/>Guardar y analizar resultados"]
    J --> D["datos.py<br/>Palabras, definiciones y dibujos"]
    M --> D
    E --> C[("estadisticas.csv")]
```
