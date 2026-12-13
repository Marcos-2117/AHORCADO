"""
CiberAhorcado - Datos del juego
Materia: Desarrollo de Software
Autor: Marcos Rosales

Aqui van las palabras (con su definicion), el maximo de errores y los dibujos.
Separar los datos de la logica permite agregar palabras sin tocar el resto del programa.
"""

# Palabras organizadas por categoria y por dificultad.
# Cada palabra es una tupla (palabra, definicion): la definicion se muestra
# al final de cada partida para que el jugador aprenda el termino.
# Las palabras van sin tildes ni enie para evitar problemas al escribir las letras.
PALABRAS = {
    "seguridad": {
        "facil": [
            ("virus", "Programa malicioso que se copia y puede dañar o alterar los equipos."),
            ("clave", "Secreto que protege el acceso a una cuenta o dispositivo."),
            ("spam", "Mensajes no deseados, muchas veces publicitarios o fraudulentos."),
            ("token", "Código temporal que sirve para confirmar tu identidad."),
        ],
        "medio": [
            ("phishing", "Engaño con mensajes o páginas falsas para robar tus datos."),
            ("malware", "Software creado para dañar, espiar o controlar un dispositivo."),
            ("firewall", "Barrera que filtra el tráfico de una red para bloquear accesos no autorizados."),
            ("cifrado", "Proceso que transforma la información para que solo la lea quien tenga la clave."),
        ],
        "dificil": [
            ("ransomware", "Malware que bloquea tus archivos y exige un pago para devolverlos."),
            ("suplantacion", "Hacerse pasar por otra persona para engañar o robar información."),
            ("autenticacion", "Proceso de comprobar que una persona es quien dice ser."),
            ("ciberseguridad", "Conjunto de prácticas para proteger sistemas y datos de ataques digitales."),
        ],
    },
    "redes": {
        "facil": [
            ("wifi", "Tecnología que permite conectarse a internet sin cables."),
            ("nube", "Almacenamiento y servicios a los que accedes por internet, sin depender de tu equipo."),
            ("datos", "Información digital que se guarda, se procesa o se envía."),
            ("enlace", "Texto o botón que te lleva a otra página web."),
        ],
        "medio": [
            ("servidor", "Computadora que ofrece información o servicios a otros equipos de una red."),
            ("internet", "Red mundial que conecta millones de dispositivos."),
            ("protocolo", "Conjunto de reglas que permite que dos dispositivos se comuniquen."),
            ("dominio", "Nombre que identifica un sitio web."),
        ],
        "dificil": [
            ("ciberacoso", "Acoso o intimidación que ocurre a través de medios digitales."),
            ("conectividad", "Capacidad de un dispositivo o de un lugar para conectarse a una red."),
            ("privacidad", "Derecho a decidir quién accede a tus datos personales."),
            ("desinformacion", "Información falsa que se difunde, a veces con la intención de engañar."),
        ],
    },
    "programacion": {
        "facil": [
            ("bucle", "Estructura que repite instrucciones mientras se cumpla una condición."),
            ("clase", "Molde que define los atributos y comportamientos de un objeto."),
            ("error", "Fallo que hace que un programa no funcione como se espera."),
            ("codigo", "Instrucciones escritas en un lenguaje de programación."),
        ],
        "medio": [
            ("funcion", "Bloque de código con nombre que realiza una tarea y se puede reutilizar."),
            ("variable", "Espacio con nombre donde se guarda un dato."),
            ("lenguaje", "Conjunto de reglas y palabras para escribir programas."),
            ("depurar", "Buscar y corregir errores en un programa."),
        ],
        "dificil": [
            ("algoritmo", "Serie ordenada de pasos para resolver un problema."),
            ("repositorio", "Lugar donde se guarda el código de un proyecto y su historial de cambios."),
            ("condicional", "Instrucción que ejecuta código solo si se cumple una condición."),
            ("arquitectura", "Forma en que se organizan las partes de un sistema de software."),
        ],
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
