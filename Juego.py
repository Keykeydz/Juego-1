import random

victorias = 0
derrotas = 0
empates = 0

opciones = ["piedra", "papel", "tijera"]

def determinar_resultado(jugador, computadora):

    if jugador == computadora:
        return "empate"

    elif (
        (jugador == "piedra" and computadora == "tijera") or
        (jugador == "papel" and computadora == "piedra") or
        (jugador == "tijera" and computadora == "papel")
    ):
        return "victoria"

    else:
        return "derrota"


def jugar():

    global victorias, derrotas, empates

    print("\n================================")
    print("     PIEDRA, PAPEL O TIJERA")
    print("================================")

    print("\nMarcador actual:")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)

    print("\nSelecciona tu jugada:")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("4. Salir")

    seleccion = input("\nIngresa una opcion: ").strip()

########## Validar seleccion------------------------------
    if seleccion == "4":
        print("\nGracias por jugar.")
        return False

    elif seleccion == "1":
        jugador = "piedra"

    elif seleccion == "2":
        jugador = "papel"

    elif seleccion == "3":
        jugador = "tijera"

    else:
        print("\nOpcion no valida. Intenta nuevamente.")
        return True

######### jugada aleatoria---------------------------- 
    computadora = random.choice(opciones)

    ##3 Mostrar elecciones
    print("\nTu eleccion:", jugador)
    print("Eleccion de la computadora:", computadora)

###Comparar jugadas--------------------------------
    resultado = determinar_resultado(jugador, computadora)

#### Mostrar y actualizar el resultado---------------------------
    if resultado == "victoria":
        print("\n¡Felicidades! Has ganado la ronda.")
        victorias += 1

    elif resultado == "derrota":
        print("\nHas perdido. Intenta nuevamente.")
        derrotas += 1

    else:
        print("\nLa partida termino en empate.")
        empates += 1

    print("\nMarcador actualizado:")
    print("Victorias:", victorias)
    print("Derrotas:", derrotas)
    print("Empates:", empates)

    return True



continuar = True

while continuar:
    continuar = jugar()

print("\n================================")
print("       RESUMEN FINAL")
print("================================")
print("Victorias:", victorias)
print("Derrotas:", derrotas)
print("Empates:", empates)
print("Gracias por utilizar el programa.")
