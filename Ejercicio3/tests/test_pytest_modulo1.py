import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.modulo1.funciones import estaEnLista, estaEnRango


@pytest.fixture
def lista_ejercicio():
    return [6, 14, 11, 3, 2, 1, 15, 19]


@pytest.mark.parametrize(
    "valor, minimo, maximo",
    [
        (10, 1, 20),
        (1, 1, 20),
        (20, 1, 20),
        (5, 5, 5),
        (-5, -10, 0),
        (5.5, 1, 10),
    ],
)
def test_esta_en_rango_validos(valor, minimo, maximo):
    assert estaEnRango(valor, minimo, maximo) is True


@pytest.mark.parametrize(
    "valor, minimo, maximo",
    [
        (0, 1, 20),
        (21, 1, 20),
        (-1, 1, 20),
        (20.01, 1, 20),
        (10, 20, 1),
        (5, 10, 5),
    ],
)
def test_esta_en_rango_fuera_o_invertido(valor, minimo, maximo):
    assert estaEnRango(valor, minimo, maximo) is False


@pytest.mark.parametrize(
    "valor, minimo, maximo",
    [
        (True, 1, 20),
        (False, 0, 20),
        (1, False, True),
        ("10", 1, 20),
        (None, 1, 20),
        ([10], 1, 20),
        (10, "1", 20),
        (10, 1, None),
    ],
)
def test_esta_en_rango_tipos_invalidos(valor, minimo, maximo):
    assert estaEnRango(valor, minimo, maximo) is False


@pytest.mark.parametrize("valor", [6, 1, 19, 15])
def test_esta_en_lista_presentes(valor, lista_ejercicio):
    assert estaEnLista(valor, lista_ejercicio) is True


@pytest.mark.parametrize("valor", [0, 4, 20, -6])
def test_esta_en_lista_ausentes(valor, lista_ejercicio):
    assert estaEnLista(valor, lista_ejercicio) is False


def test_esta_en_lista_colecciones_y_vacia():
    assert estaEnLista(6, []) is False
    assert estaEnLista(3, (1, 2, 3)) is True
    assert estaEnLista(3, {1, 2, 3}) is True


@pytest.mark.parametrize(
    "valor, lista, esperado",
    [
        (True, [1, 6, 14], False),
        (False, [0, 1, 2], False),
        (1, [True, False], False),
        (True, [True, False], True),
        ("6", [6, 14], False),
        (None, [6, 14], False),
        (6, None, False),
        (6, 61411, False),
        ("a", "abc", False),
    ],
)
def test_esta_en_lista_booleanos_y_tipos(valor, lista, esperado):
    assert estaEnLista(valor, lista) is esperado