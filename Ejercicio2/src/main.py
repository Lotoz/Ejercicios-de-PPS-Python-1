from modulo1.funciones import esBinario, binarioADecimal


def main():
    entrada = input("Introduce un número binario: ").strip()
    if esBinario(entrada):
        decimal = binarioADecimal(entrada)
        print(f"El número binario {entrada} en formato decimal es: {decimal}")
    else:
        print("Error: El valor introducido no corresponde a un número binario válido (solo se permiten 0 y 1).")


if __name__ == "__main__":
    main()