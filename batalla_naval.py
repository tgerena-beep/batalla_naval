"""
Batalla Naval para dos jugadores en el mismo computador.
Proyecto final - Programación de computadores.
"""

import os
import random

# ---------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------
TAMANO = 8
AGUA = "~"
BARCO = "B"
IMPACTO = "X"
FALLO = "o"
ARCHIVO_ESTADISTICAS = "estadisticas.txt"

FLOTA = [
    ("Portaaviones", 5),
    ("Acorazado", 4),
    ("Crucero", 3),
    ("Submarino", 3),
    ("Destructor", 2),
]


# ---------------------------------------------------------------
# Pantalla y entrada de datos
# ---------------------------------------------------------------
def limpiar_pantalla():
    """Borra la consola para que un jugador no vea lo del otro."""
    os.system("cls" if os.name == "nt" else "clear")


def pausa(mensaje="Presiona Enter para continuar..."):
    """Espera a que el usuario presione Enter."""
    input(mensaje)


def pedir_opcion(texto, opciones_validas):
    """Pide una opción hasta que sea una de las válidas."""
    while True:
        opcion = input(texto).strip().upper()
        if opcion in opciones_validas:
            return opcion
        print("Opción inválida. Intenta de nuevo.")


def pedir_nombre(numero, nombre_prohibido=""):
    """Pide el nombre de un jugador (no vacío y distinto del otro)."""
    while True:
        nombre = input(f"Nombre del jugador {numero}: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacío.")
        elif nombre.lower() == nombre_prohibido.lower():
            print("Los jugadores deben tener nombres distintos.")
        else:
            return nombre


def pedir_coordenada():
    """Pide una coordenada como B3 hasta que sea válida; devuelve (fila, col)."""
    while True:
        texto = input("Coordenada (ej. B3): ").strip().upper()
        if len(texto) >= 2 and texto[0].isalpha() and texto[1:].isdecimal():
            fila = ord(texto[0]) - ord("A")
            col = int(texto[1:]) - 1
            if 0 <= fila < TAMANO and 0 <= col < TAMANO:
                return fila, col
        letra_final = chr(ord("A") + TAMANO - 1)
        print(f"Coordenada inválida. Usa una letra de A a {letra_final} "
              f"y un número del 1 al {TAMANO}.")


# ---------------------------------------------------------------
# Tableros
# ---------------------------------------------------------------
def crear_tablero():
    """Devuelve un tablero de TAMANO x TAMANO lleno de agua."""
    tablero = []
    for fila in range(TAMANO):
        tablero.append([AGUA] * TAMANO)
    return tablero


def mostrar_tablero(tablero):
    """Imprime el tablero con números de columna y letras de fila."""
    print("   " + " ".join(str(c + 1) for c in range(TAMANO)))
    for i, fila in enumerate(tablero):
        letra = chr(ord("A") + i)
        print(letra + "  " + " ".join(fila))


# ---------------------------------------------------------------
# Ubicación de barcos
# ---------------------------------------------------------------
def puede_colocar(tablero, fila, col, largo, horizontal):
    """Revisa que el barco quepa en el tablero y no pise a otro."""
    for i in range(largo):
        f = fila if horizontal else fila + i
        c = col + i if horizontal else col
        if f >= TAMANO or c >= TAMANO:
            return False
        if tablero[f][c] != AGUA:
            return False
    return True


def colocar_barco(tablero, fila, col, largo, horizontal):
    """Coloca el barco en el tablero y devuelve las casillas que ocupa."""
    casillas = []
    for i in range(largo):
        f = fila if horizontal else fila + i
        c = col + i if horizontal else col
        tablero[f][c] = BARCO
        casillas.append((f, c))
    return casillas


def colocar_flota_aleatoria(tablero):
    """Ubica toda la flota al azar y devuelve la lista de barcos."""
    barcos = []
    for nombre, largo in FLOTA:
        colocado = False
        while not colocado:
            fila = random.randint(0, TAMANO - 1)
            col = random.randint(0, TAMANO - 1)
            horizontal = random.choice([True, False])
            if puede_colocar(tablero, fila, col, largo, horizontal):
                casillas = colocar_barco(tablero, fila, col, largo, horizontal)
                barcos.append({"nombre": nombre, "casillas": casillas})
                colocado = True
    return barcos


def colocar_flota_manual(tablero):
    """Deja que el jugador ubique cada barco escogiendo coordenada y orientación."""
    barcos = []
    for nombre, largo in FLOTA:
        colocado = False
        while not colocado:
            limpiar_pantalla()
            print("Tu tablero:")
            mostrar_tablero(tablero)
            print(f"\nUbica tu {nombre} (ocupa {largo} casillas).")
            print("Elige la casilla inicial; el barco se extiende hacia la "
                  "derecha (H) o hacia abajo (V).")
            fila, col = pedir_coordenada()
            orientacion = pedir_opcion("Orientación (H/V): ", ["H", "V"])
            horizontal = orientacion == "H"
            if puede_colocar(tablero, fila, col, largo, horizontal):
                casillas = colocar_barco(tablero, fila, col, largo, horizontal)
                barcos.append({"nombre": nombre, "casillas": casillas})
                colocado = True
            else:
                print("No se puede: el barco se sale del tablero o choca con otro.")
                pausa()
    limpiar_pantalla()
    print("Tu tablero final:")
    mostrar_tablero(tablero)
    pausa("\nPresiona Enter para ocultar tu tablero...")
    return barcos


# ---------------------------------------------------------------
# Disparos y barcos hundidos
# ---------------------------------------------------------------
def disparar(tablero, tablero_disparos, fila, col):
    """Registra el disparo y devuelve 'repetido', 'impacto' o 'agua'."""
    if tablero_disparos[fila][col] != AGUA:
        return "repetido"
    if tablero[fila][col] == BARCO:
        tablero_disparos[fila][col] = IMPACTO
        return "impacto"
    tablero_disparos[fila][col] = FALLO
    return "agua"


def partes_sin_impactar(tablero_disparos, casillas):
    """Cuenta, de forma recursiva, cuántas casillas del barco no han sido impactadas."""
    if len(casillas) == 0:          # caso base: no hay más casillas por revisar
        return 0
    fila, col = casillas[0]
    if tablero_disparos[fila][col] == IMPACTO:
        pendiente = 0
    else:
        pendiente = 1
    return pendiente + partes_sin_impactar(tablero_disparos, casillas[1:])


def barco_hundido(tablero_disparos, casillas):
    """Un barco está hundido cuando no le quedan partes sin impactar."""
    return partes_sin_impactar(tablero_disparos, casillas) == 0


def buscar_barco(barcos, fila, col):
    """Devuelve el barco que ocupa esa casilla (o None si no hay)."""
    for barco in barcos:
        if (fila, col) in barco["casillas"]:
            return barco
    return None


def todos_hundidos(tablero_disparos, barcos):
    """True si todos los barcos de la lista ya están hundidos."""
    for barco in barcos:
        if not barco_hundido(tablero_disparos, barco["casillas"]):
            return False
    return True


# ---------------------------------------------------------------
# Estadísticas (lectura y escritura de archivo de texto)
# Formato del archivo:
#   línea 1: número de partidas
#   siguientes: nombre,victorias
# ---------------------------------------------------------------
def leer_estadisticas():
    """Lee el archivo y devuelve (partidas, {nombre: victorias})."""
    partidas = 0
    victorias = {}
    if not os.path.exists(ARCHIVO_ESTADISTICAS):
        return partidas, victorias
    try:
        with open(ARCHIVO_ESTADISTICAS, "r", encoding="utf-8") as archivo:
            lineas = archivo.read().splitlines()
        partidas = int(lineas[0])
        for linea in lineas[1:]:
            nombre, cantidad = linea.rsplit(",", 1)
            victorias[nombre] = int(cantidad)
    except (ValueError, IndexError):
        print("El archivo de estadísticas está dañado; se empezará de cero.")
        return 0, {}
    return partidas, victorias


def guardar_estadisticas(partidas, victorias):
    """Escribe las estadísticas en el archivo de texto."""
    with open(ARCHIVO_ESTADISTICAS, "w", encoding="utf-8") as archivo:
        archivo.write(str(partidas) + "\n")
        for nombre, cantidad in victorias.items():
            archivo.write(f"{nombre},{cantidad}\n")


def registrar_victoria(ganador):
    """Suma una partida y una victoria al ganador, y guarda el archivo."""
    partidas, victorias = leer_estadisticas()
    partidas += 1
    victorias[ganador] = victorias.get(ganador, 0) + 1
    guardar_estadisticas(partidas, victorias)


def mostrar_estadisticas():
    """Muestra el número de partidas y las victorias de cada jugador."""
    partidas, victorias = leer_estadisticas()
    print("\n=== ESTADÍSTICAS ===")
    if partidas == 0:
        print("Todavía no hay partidas registradas.")
        return
    print(f"Partidas jugadas: {partidas}")
    for nombre, cantidad in sorted(victorias.items(), key=lambda par: -par[1]):
        print(f"  {nombre}: {cantidad} victoria(s)")


# ---------------------------------------------------------------
# Partida
# ---------------------------------------------------------------
def preparar_jugador(nombre):
    """Crea los tableros del jugador y ubica sus barcos."""
    jugador = {
        "nombre": nombre,
        "tablero": crear_tablero(),
        "disparos": crear_tablero(),
        "barcos": [],
    }
    limpiar_pantalla()
    print(f"Turno de {nombre}: ubica tus barcos (que no mire el otro jugador).")
    opcion = pedir_opcion("¿Cómo quieres ubicarlos? M = manual, A = aleatoria: ",
                          ["M", "A"])
    if opcion == "M":
        jugador["barcos"] = colocar_flota_manual(jugador["tablero"])
    else:
        jugador["barcos"] = colocar_flota_aleatoria(jugador["tablero"])
    limpiar_pantalla()
    return jugador


def jugar_turno(atacante, rival):
    """Un turno: el atacante dispara al rival. Devuelve True si gana."""
    limpiar_pantalla()
    print(f"=== Turno de {atacante['nombre']} ===")
    print("Tus disparos (X = impacto, o = agua):")
    mostrar_tablero(atacante["disparos"])

    resultado = "repetido"
    while resultado == "repetido":
        fila, col = pedir_coordenada()
        resultado = disparar(rival["tablero"], atacante["disparos"], fila, col)
        if resultado == "repetido":
            print("Ya disparaste a esa casilla. Elige otra.")

    if resultado == "agua":
        print("\nAgua...")
    else:
        print("\n¡Impacto!")
        barco = buscar_barco(rival["barcos"], fila, col)
        if barco_hundido(atacante["disparos"], barco["casillas"]):
            print(f"¡Hundiste el {barco['nombre']} de {rival['nombre']}!")

    if todos_hundidos(atacante["disparos"], rival["barcos"]):
        return True
    pausa(f"\nPresiona Enter y pasa el computador a {rival['nombre']}...")
    return False


def jugar_partida():
    """Organiza una partida completa entre dos jugadores."""
    nombre1 = pedir_nombre(1)
    nombre2 = pedir_nombre(2, nombre1)
    jugador1 = preparar_jugador(nombre1)
    jugador2 = preparar_jugador(nombre2)

    turno_de = jugador1
    otro = jugador2
    hay_ganador = False
    while not hay_ganador:
        hay_ganador = jugar_turno(turno_de, otro)
        if not hay_ganador:
            turno_de, otro = otro, turno_de

    print(f"\n*** ¡{turno_de['nombre']} ganó la partida! ***")
    registrar_victoria(turno_de["nombre"])
    print("Estadísticas guardadas.")


# ---------------------------------------------------------------
# Menú principal
# ---------------------------------------------------------------
def mostrar_instrucciones():
    """Explica cómo se juega."""
    print("\n=== INSTRUCCIONES ===")
    print(f"- Cada jugador tiene un tablero de {TAMANO}x{TAMANO} y cinco barcos:")
    for nombre, largo in FLOTA:
        print(f"    {nombre}: {largo} casillas")
    print("- Primero cada jugador ubica sus barcos (manual o aleatoria).")
    print("- Luego se turnan para disparar escribiendo una coordenada, ej. B3.")
    print("- X = impacto, o = agua.")
    print("- Gana quien hunda primero todos los barcos del rival.")


def menu():
    """Muestra el menú principal hasta que el usuario decida salir."""
    salir = False
    while not salir:
        print("\n=== BATALLA NAVAL ===")
        print("1. Jugar")
        print("2. Estadísticas")
        print("3. Instrucciones")
        print("4. Salir")
        opcion = pedir_opcion("Elige una opción: ", ["1", "2", "3", "4"])
        if opcion == "1":
            jugar_partida()
        elif opcion == "2":
            mostrar_estadisticas()
        elif opcion == "3":
            mostrar_instrucciones()
        else:
            print("¡Hasta pronto!")
            salir = True


if __name__ == "__main__":
    menu()