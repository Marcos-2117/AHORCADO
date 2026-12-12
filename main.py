"""
CiberAhorcado - Aprende seguridad digital jugando
Materia: Desarrollo de Software
Autor: Marcos Rosales

Programa principal: muestra el menu y conecta el juego con las estadisticas.
Ejecutar con:  python main.py
"""

from datos import PALABRAS, DIFICULTADES
from juego import jugar
from estadisticas import guardar_partida, mostrar_estadisticas


def elegir_opcion(titulo, opciones):
    """
    Muestra una lista numerada y devuelve la opcion elegida.
    Se reutiliza para el menu principal, las categorias y la dificultad.
    """
    print(f"\n{titulo}")
    # BUCLE FOR: numera y muestra cada opcion
    for i, opcion in enumerate(opciones, start=1):
        print(f"  {i}. {opcion}")

    # BUCLE WHILE: repite hasta que el jugador escriba un numero valido
    while True:
        eleccion = input("Elige una opcion: ").strip()
        if eleccion.isdigit() and 1 <= int(eleccion) <= len(opciones):
            return opciones[int(eleccion) - 1]
        print("Opcion invalida. Escribe el numero de una opcion.")


def mostrar_marcador(marcador):
    """Muestra cuantas partidas ha ganado y perdido el jugador en esta sesion."""
    print("\n--- MARCADOR DE LA SESION ---")
    print(f"Ganadas:  {marcador['ganadas']}")
    print(f"Perdidas: {marcador['perdidas']}")


def pedir_jugador():
    """Pide un nombre o apodo para identificar las partidas en las estadisticas."""
    nombre = input("Escribe tu nombre o apodo: ").strip()
    if nombre == "":
        return "anonimo"
    return nombre


def main():
    """Menu principal: permite jugar varias partidas, ver estadisticas y salir."""
    print("=" * 38)
    print("   CIBERAHORCADO")
    print("   Aprende seguridad digital jugando")
    print("=" * 38)

    jugador = pedir_jugador()
    marcador = {"ganadas": 0, "perdidas": 0}

    # BUCLE: el programa sigue hasta que el jugador elija "Salir"
    while True:
        opcion = elegir_opcion("MENU PRINCIPAL", ["Jugar", "Ver estadisticas", "Salir"])

        # CONDICIONAL: cada opcion del menu hace una cosa distinta
        if opcion == "Jugar":
            categoria = elegir_opcion("Elige una categoria:", list(PALABRAS.keys()))
            dificultad = elegir_opcion("Elige la dificultad:", DIFICULTADES)

            resultado = jugar(categoria, dificultad)
            guardar_partida(jugador, categoria, dificultad, resultado)

            if resultado["gano"]:
                marcador["ganadas"] += 1
            else:
                marcador["perdidas"] += 1
            mostrar_marcador(marcador)

        elif opcion == "Ver estadisticas":
            mostrar_estadisticas()

        else:
            break

    print(f"\nGracias por jugar, {jugador}. Hasta pronto!")


# Esta linea hace que main() se ejecute solo cuando corres este archivo directamente
if __name__ == "__main__":
    main()
