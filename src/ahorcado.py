"""
Juego del Ahorcado (version con categorias, dificultad y marcador)
Materia: Desarrollo de Software
Autor: Marcos Rosales

El programa elige una palabra al azar segun la categoria y la dificultad
que escoja el jugador. Hay que adivinarla letra por letra antes de
agotar los errores permitidos.
"""

import random

# ---------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------

# Palabras organizadas por categoria y por dificultad.
# (sin tildes para evitar problemas al escribir las letras)
PALABRAS = {
    "programacion": {
        "facil":   ["bucle", "clase", "datos", "error"],
        "medio":   ["funcion", "variable", "teclado", "lenguaje"],
        "dificil": ["algoritmo", "repositorio", "condicional", "computadora"],
    },
    "animales": {
        "facil":   ["gato", "perro", "pato", "vaca"],
        "medio":   ["elefante", "caballo", "tortuga", "leopardo"],
        "dificil": ["hipopotamo", "cocodrilo", "murcielago", "rinoceronte"],
    },
    "frutas": {
        "facil":   ["pera", "uva", "kiwi", "mango"],
        "medio":   ["manzana", "naranja", "platano", "sandia"],
        "dificil": ["maracuya", "frambuesa", "mandarina", "albaricoque"],
    },
}

DIFICULTADES = ["facil", "medio", "dificil"]

# Cantidad de errores permitidos antes de perder
MAX_ERRORES = 6

# Dibujo del ahorcado: el indice corresponde a la cantidad de errores (0 a 6)
DIBUJOS = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]


# ---------------------------------------------------------------
# FUNCIONES DEL MENU
# ---------------------------------------------------------------

def elegir_opcion(titulo, opciones):
    """
    Muestra una lista numerada y devuelve la opcion elegida.
    Se reutiliza para el menu de categorias y el de dificultad.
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
    """Muestra cuantas partidas ha ganado y perdido el jugador."""
    print("\n--- MARCADOR ---")
    print(f"Ganadas:  {marcador['ganadas']}")
    print(f"Perdidas: {marcador['perdidas']}")


# ---------------------------------------------------------------
# FUNCIONES DEL JUEGO
# ---------------------------------------------------------------

def elegir_palabra(categoria, dificultad):
    """Devuelve una palabra al azar de la categoria y dificultad elegidas."""
    return random.choice(PALABRAS[categoria][dificultad])


def construir_estado(palabra, letras_adivinadas):
    """
    Arma el texto que se muestra al jugador.
    Ejemplo: palabra 'python', adivinadas 'p' y 'o' -> 'p _ _ _ o _'
    """
    estado = ""
    # BUCLE FOR: recorremos cada letra de la palabra
    for letra in palabra:
        if letra in letras_adivinadas:   # CONDICIONAL
            estado += letra + " "
        else:
            estado += "_ "
    return estado.strip()


def palabra_completa(palabra, letras_adivinadas):
    """Devuelve True si el jugador ya adivino todas las letras."""
    for letra in palabra:
        if letra not in letras_adivinadas:
            return False   # basta una letra faltante para que no este completa
    return True


def pedir_letra(letras_usadas):
    """
    Pide una letra al jugador y la valida.
    Se repite hasta que ingrese una letra correcta y que no haya usado.
    """
    # BUCLE WHILE: no termina hasta que la entrada sea valida
    while True:
        letra = input("Ingresa una letra: ").lower().strip()

        if len(letra) != 1 or not letra.isalpha():
            print("Entrada invalida. Escribe solo UNA letra.")
        elif letra in letras_usadas:
            print("Ya usaste esa letra. Prueba con otra.")
        else:
            return letra


def jugar(categoria, dificultad):
    """
    Controla una partida completa.
    Devuelve True si el jugador gana y False si pierde.
    """
    palabra = elegir_palabra(categoria, dificultad)
    letras_adivinadas = []   # letras correctas
    letras_usadas = []       # todas las letras que el jugador ha probado
    errores = 0

    print(f"\n--- NUEVA PARTIDA ({categoria}, {dificultad}) ---")
    print(f"La palabra tiene {len(palabra)} letras.")

    # En modo facil se regala la primera letra como pista
    if dificultad == "facil":
        letras_adivinadas.append(palabra[0])
        letras_usadas.append(palabra[0])
        print(f"Pista: la palabra empieza con '{palabra[0]}'.")

    # BUCLE PRINCIPAL: continua mientras queden intentos
    while errores < MAX_ERRORES:
        print(DIBUJOS[errores])
        print("\nPalabra:", construir_estado(palabra, letras_adivinadas))
        print("Letras usadas:", ", ".join(letras_usadas) if letras_usadas else "ninguna")
        print(f"Errores: {errores}/{MAX_ERRORES}")

        letra = pedir_letra(letras_usadas)
        letras_usadas.append(letra)

        # CONDICIONAL: acierto o error
        if letra in palabra:
            letras_adivinadas.append(letra)
            print("Bien! La letra esta en la palabra.")

            # Si ya adivino todo, gana y termina la partida
            if palabra_completa(palabra, letras_adivinadas):
                print("\nFELICIDADES! Adivinaste la palabra:", palabra.upper())
                return True
        else:
            errores += 1
            print("Esa letra no esta en la palabra.")

    # Si sale del bucle sin ganar, perdio
    print(DIBUJOS[errores])
    print("\nPERDISTE. La palabra era:", palabra.upper())
    return False


def main():
    """Menu principal: permite jugar varias partidas y lleva el marcador."""
    print("=" * 30)
    print("   JUEGO DEL AHORCADO")
    print("=" * 30)

    marcador = {"ganadas": 0, "perdidas": 0}

    seguir = "s"
    # BUCLE: repite el juego mientras el jugador quiera
    while seguir == "s":
        categoria = elegir_opcion("Elige una categoria:", list(PALABRAS.keys()))
        dificultad = elegir_opcion("Elige la dificultad:", DIFICULTADES)

        gano = jugar(categoria, dificultad)

        # CONDICIONAL: actualizar el marcador
        if gano:
            marcador["ganadas"] += 1
        else:
            marcador["perdidas"] += 1

        mostrar_marcador(marcador)
        seguir = input("\nQuieres jugar otra vez? (s/n): ").lower().strip()

    print("Gracias por jugar. Hasta pronto!")


# Esta linea hace que main() se ejecute solo cuando corres este archivo directamente
if __name__ == "__main__":
    main()
