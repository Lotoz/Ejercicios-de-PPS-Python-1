import sys
from pathlib import Path

import pytest

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.modulo1.funciones import binarioADecimal, esBinario


@pytest.mark.parametrize(
    "cadena",
    ["0", "1", "1001", "0000", "11111111", "10101010101010101010"],
)
def test_es_binario_validos(cadena):
    assert esBinario(cadena) is True


@pytest.mark.parametrize(
    "cadena",
    ["Hola", "102", "10a1", "0b101", "-101", "10.1", "", "   ", " 101", "101 ", "10 1"],
)
def test_es_binario_invalidos(cadena):
    assert esBinario(cadena) is False


@pytest.mark.parametrize(
    "entrada",
    [None, 1001, 10.1, True, False, ["1", "0"], {"1", "0"}],
)
def test_es_binario_tipos_erroneos(entrada):
    assert esBinario(entrada) is False


@pytest.mark.parametrize(
    "binario, esperado",
    [
        ("0", 0),
        ("1", 1),
        ("1001", 9),
        ("00101", 5),
        ("11111111", 255),
    ],
)
def test_binario_a_decimal_validos(binario, esperado):
    assert binarioADecimal(binario) == esperado


@pytest.mark.parametrize(
    "entrada",
    ["", "   ", "Hola", "102", "-101", "0b101", None, 1001, True],
)
def test_binario_a_decimal_lanza_value_error(entrada):
    with pytest.raises(ValueError):
        binarioADecimal(entrada)