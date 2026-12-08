def estaEnRango(valor, minimo, maximo):
    """
    Devuelve True o False determinando si valor se encuentra entre
    el minimo y el maximo (ambos incluidos).
    """
    if (
        isinstance(valor, bool)
        or isinstance(minimo, bool)
        or isinstance(maximo, bool)
    ):
        return False

    if not all(isinstance(x, (int, float)) for x in (valor, minimo, maximo)):
        return False

    if minimo > maximo:
        return False

    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    """
    Devuelve True o False determinando si el valor está en la lista.
    """
    if not isinstance(lista, (list, tuple, set)):
        return False

    if isinstance(valor, bool):
        return any(isinstance(item, bool) and item == valor for item in lista)

    return any(not isinstance(item, bool) and item == valor for item in lista)