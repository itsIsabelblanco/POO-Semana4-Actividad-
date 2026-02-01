def menu():
    print("--- MENU ---")
    print("1. Saludar")
    print("2. Salir")
    opcion = input("seleccione una opcion")
    return opcion

while True:
    choice = menu()
    if choice == "1":
        print("¡Hola! Estas usando una cli en python.")
    elif choice == "2":
        break
    else:
        print("Opcion invalida")

