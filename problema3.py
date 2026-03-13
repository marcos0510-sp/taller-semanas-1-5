import random

def generar_contrasena(longitud):
    mayusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    minusculas = 'abcdefghijklmnopqrstuvwxyz'
    numeros = '0123456789'
    especiales = '!@#$%'

    todos_caracteres = mayusculas + minusculas + numeros + especiales

    contrasena = ''
    for _ in range(longitud):
        contrasena += random.choice(todos_caracteres)

    return contrasena

def main():
    while True:
        try:
            longitud = int(input("Ingrese la longitud de la contraseña (mínimo 8, máximo 20): "))
            if longitud < 8 or longitud > 20:
                print("La longitud debe estar entre 8 y 20 caracteres.")
                continue
        except ValueError:
            print("Por favor, ingrese un número válido.")
            continue

        contrasena = generar_contrasena(longitud)
        print(f"Contraseña generada: {contrasena}")

        otra = input("¿Quieres generar otra contraseña? (s/n): ").lower()
        if otra != 's':
            break

if __name__ == "__main__":
    main()
