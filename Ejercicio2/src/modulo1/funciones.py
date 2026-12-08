def esBinario(strbinario):
    """
    Devuelve True o False si la cadena de caracteres (strbinario) que se ha
    pasado como parametro contiene una cadena binaria valida.
    """
    if not isinstance(strbinario, str) or len(strbinario) == 0:
        return False

    for caracter in strbinario:
        if caracter not in ("0", "1"):
            return False

    return True


def binarioADecimal(strbinario):
    """
    Convierte una cadena binaria valida a su representacion entera en decimal.
    Lanza ValueError si la cadena no es un numero binario valido.
    """
    if not esBinario(strbinario):
        raise ValueError(f"La cadena '{strbinario}' no es un numero binario valido.")

    return int(strbinario, 2)

