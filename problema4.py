import random


def obtener_eleccion_usuario():
    opciones_validas = {
        "p": "piedra",
        "pa": "papel",
        "t": "tijera",
        "piedra": "piedra",
        "papel": "papel",
        "tijera": "tijera",
    }

    while True:
        entrada = input("Elige (piedra, papel, tijera) o 'salir' para terminar: ").strip().lower()
        if entrada == "salir":
            return None

        eleccion = opciones_validas.get(entrada)
        if eleccion:
            return eleccion

        print("Opción no válida. Intenta de nuevo.")


def obtener_eleccion_maquina():
    return random.choice(["piedra", "papel", "tijera"])


def determinar_ganador(usuario, maquina):
    if usuario == maquina:
        return "empate"

    reglas = {
        "piedra": "tijera",  # piedra gana a tijera
        "tijera": "papel",  # tijera gana a papel
        "papel": "piedra",  # papel gana a piedra
    }

    if reglas[usuario] == maquina:
        return "usuario"
    return "maquina"


def main():
    victorias_usuario = 0
    victorias_maquina = 0

    while True:
        usuario = obtener_eleccion_usuario()
        if usuario is None:
            break

        maquina = obtener_eleccion_maquina()
        ganador = determinar_ganador(usuario, maquina)

        print(f"Usuario: {usuario}  -  Máquina: {maquina}")

        if ganador == "empate":
            print("Resultado: Empate")
        elif ganador == "usuario":
            victorias_usuario += 1
            print("Resultado: ¡Ganaste!")
        else:
            victorias_maquina += 1
            print("Resultado: Ganó la máquina")

        print(f"Marcador -> Usuario: {victorias_usuario} | Máquina: {victorias_maquina}\n")

    print("Gracias por jugar. ¡Hasta luego!")
    print(f"Resultado final -> Usuario: {victorias_usuario} | Máquina: {victorias_maquina}")


if __name__ == "__main__":
    main()


