def main():
    cantidad = 0
    suma = 0
    mayor = None
    menor = None
    pares = 0
    impares = 0

    while True:
        try:
            valor = float(input("Ingrese un número (o 0 para terminar): "))
        except ValueError:
            print("Entrada no válida. Intente nuevamente.")
            continue

        if valor == 0:
            break

        cantidad += 1
        suma += valor

        if mayor is None or valor > mayor:
            mayor = valor
        if menor is None or valor < menor:
            menor = valor

        if valor % 2 == 0:
            pares += 1
        else:
            impares += 1

    if cantidad == 0:
        print("No se ingresaron números.")
        return

    promedio = suma / cantidad

    print(f"Cantidad total de números: {cantidad}")
    print(f"Suma de todos: {suma}")
    print(f"Promedio: {promedio}")
    print(f"Número mayor: {mayor}")
    print(f"Número menor: {menor}")
    print(f"Cantidad de números pares: {pares}")
    print(f"Cantidad de números impares: {impares}")


if __name__ == "__main__":
    main()
