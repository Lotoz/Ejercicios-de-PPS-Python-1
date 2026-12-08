from modulo1.funciones import estaEnRango, estaEnLista


def main():
    lista_numeros = [6, 14, 11, 3, 2, 1, 15, 19]
    minimo = 1
    maximo = 20

    entrada = input(f"Introduce un numero entero del {minimo} al {maximo}: ").strip()

    try:
        numero = int(entrada)
    except ValueError:
        print("Error: Debes introducir un numero entero valido.")
        return

    if not estaEnRango(numero, minimo, maximo):
        print(f"Error: El numero {numero} no está dentro del rango ({minimo}-{maximo}).")
        return

    if estaEnLista(numero, lista_numeros):
        print(f"El numero {numero} está dentro de la lista.")
    else:
        print(f"El numero {numero} no está dentro de la lista.")


if __name__ == "__main__":
    main()