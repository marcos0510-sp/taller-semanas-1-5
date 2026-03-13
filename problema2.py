# Simulador de Cajero Automático

saldo = 1000.0

while True:
    print("\n--- Cajero Automático ---")
    print("1. Ver saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir")

    opcion = input("Seleccione una opción (1-4): ")

    if opcion == "1":
        print(f"Su saldo actual es: ${saldo:.2f}")
    elif opcion == "2":
        try:
            monto = float(input("Ingrese el monto a depositar: $"))
            if monto > 0:
                saldo += monto
                print(f"Depósito exitoso. Nuevo saldo: ${saldo:.2f}")
            else:
                print("El monto debe ser positivo.")
        except ValueError:
            print("Monto inválido. Ingrese un número.")
    elif opcion == "3":
        try:
            monto = float(input("Ingrese el monto a retirar: $"))
            if monto > 0:
                if monto <= saldo:
                    saldo -= monto
                    print(f"Retiro exitoso. Nuevo saldo: ${saldo:.2f}")
                else:
                    print("Saldo insuficiente.")
            else:
                print("El monto debe ser positivo.")
        except ValueError:
            print("Monto inválido. Ingrese un número.")
    elif opcion == "4":
        print("Gracias por usar el cajero automático. ¡Hasta luego!")
        break
    else:
        print("Opción inválida. Intente de nuevo.")