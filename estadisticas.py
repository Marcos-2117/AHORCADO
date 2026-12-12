"""
CiberAhorcado - Registro y analisis de estadisticas
Materia: Desarrollo de Software
Autor: Marcos Rosales

Guarda cada partida en un archivo CSV y permite ver un resumen.
Estos datos sirven como evidencia para analizar como juega la gente.
"""

import csv
import os
from datetime import datetime

# El archivo se guarda junto al programa, sin importar desde donde se ejecute
ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "estadisticas.csv")

# Columnas del archivo CSV
CAMPOS = ["fecha", "jugador", "categoria", "dificultad", "palabra", "resultado", "errores"]


def guardar_partida(jugador, categoria, dificultad, resultado):
    """Agrega una fila al CSV con los datos de la partida que acaba de terminar."""
    existe = os.path.exists(ARCHIVO)

    # "a" = append: agrega al final sin borrar lo anterior
    with open(ARCHIVO, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)

        # CONDICIONAL: la primera vez se escribe la fila de encabezados
        if not existe:
            escritor.writeheader()

        escritor.writerow({
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "jugador": jugador,
            "categoria": categoria,
            "dificultad": dificultad,
            "palabra": resultado["palabra"],
            "resultado": "ganada" if resultado["gano"] else "perdida",
            "errores": resultado["errores"],
        })


def leer_partidas():
    """Devuelve una lista con todas las partidas guardadas (lista vacia si no hay archivo)."""
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def porcentaje(ganadas, total):
    """Calcula el porcentaje de partidas ganadas (evita dividir entre cero)."""
    if total == 0:
        return 0
    return round(100 * ganadas / total)


def agrupar_por(partidas, campo):
    """
    Agrupa las partidas por un campo (categoria, dificultad o jugador).
    Devuelve un diccionario {valor: [ganadas, total]}.
    """
    grupos = {}
    # BUCLE FOR: revisamos cada partida
    for partida in partidas:
        if partida[campo] not in grupos:
            grupos[partida[campo]] = [0, 0]
        grupos[partida[campo]][1] += 1               # suma al total
        if partida["resultado"] == "ganada":          # CONDICIONAL
            grupos[partida[campo]][0] += 1           # suma a las ganadas
    return grupos


def mostrar_estadisticas():
    """Imprime un resumen de todas las partidas registradas."""
    partidas = leer_partidas()

    if not partidas:
        print("\nAun no hay partidas registradas. Juega primero para ver estadisticas.")
        return

    total = len(partidas)
    ganadas = sum(1 for p in partidas if p["resultado"] == "ganada")

    print("\n--- ESTADISTICAS ---")
    print(f"Partidas jugadas: {total}")
    print(f"Ganadas: {ganadas} ({porcentaje(ganadas, total)}%)")

    # Resumen por categoria, dificultad y jugador
    for campo, titulo in [("categoria", "Por categoria"),
                          ("dificultad", "Por dificultad"),
                          ("jugador", "Por jugador")]:
        print(f"\n{titulo}:")
        for valor, (g, t) in agrupar_por(partidas, campo).items():
            print(f"  {valor}: {g} de {t} ganadas ({porcentaje(g, t)}%)")

    # Palabras que mas se pierden (sirve para ver que terminos cuestan mas)
    falladas = {}
    for partida in partidas:
        if partida["resultado"] == "perdida":
            falladas[partida["palabra"]] = falladas.get(partida["palabra"], 0) + 1

    print("\nPalabras mas falladas:")
    if falladas:
        # Ordena de mayor a menor numero de fallos y toma las 3 primeras
        top = sorted(falladas.items(), key=lambda par: par[1], reverse=True)[:3]
        for palabra, veces in top:
            print(f"  {palabra}: {veces} vez/veces")
    else:
        print("  ninguna todavia")
