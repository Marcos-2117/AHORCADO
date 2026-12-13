"""
CiberAhorcado - Logica del juego
Materia: Desarrollo de Software
Autor: Marcos Rosales

Contiene todo lo necesario para jugar UNA partida.
"""

import random

from datos import PALABRAS, MAX_ERRORES, DIBUJOS


def elegir_palabra(categoria, dificultad):
    """Devuelve (palabra, definicion) al azar de la categoria y dificultad elegidas."""
    return random.choice(PALABRAS[categoria][dificultad])


def construir_estado(palabra, letras_adivinadas):
    """
    Arma el texto que se muestra al jugador.
    Ejemplo: palabra 'clave', adivinadas 'c' y 'a' -> 'c _ a _ _'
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
    Devuelve un diccionario con el resultado: palabra, definicion, gano y errores.
    """
    palabra, definicion = elegir_palabra(categoria, dificultad)
    letras_adivinadas = []   # letras correctas
    letras_usadas = []       # todas las letras que el jugador ha probado
    errores = 0
    gano = False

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

            # Si ya adivino todo, gana y se sale del bucle con break
            if palabra_completa(palabra, letras_adivinadas):
                gano = True
                break
        else:
            errores += 1
            print("Esa letra no esta en la palabra.")

    # Mensaje final segun el resultado
    if gano:
        print("\nFELICIDADES! Adivinaste la palabra:", palabra.upper())
    else:
        print(DIBUJOS[errores])
        print("\nPERDISTE. La palabra era:", palabra.upper())

    # Parte educativa: siempre se muestra que significa la palabra
    print(f"\nAprende: {palabra.upper()} -> {definicion}")

    return {"palabra": palabra, "definicion": definicion, "gano": gano, "errores": errores}
