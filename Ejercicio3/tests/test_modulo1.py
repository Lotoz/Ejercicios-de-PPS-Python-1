import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.modulo1.funciones import estaEnLista, estaEnRango


class TestEstaEnRango(unittest.TestCase):
    def test_valores_dentro_de_rango(self):
        self.assertTrue(estaEnRango(10, 1, 20))
        self.assertTrue(estaEnRango(1, 1, 20))
        self.assertTrue(estaEnRango(20, 1, 20))
        self.assertTrue(estaEnRango(5, 5, 5))
        self.assertTrue(estaEnRango(-5, -10, 0))
        self.assertTrue(estaEnRango(5.5, 1, 10))

    def test_valores_fuera_de_rango(self):
        self.assertFalse(estaEnRango(0, 1, 20))
        self.assertFalse(estaEnRango(21, 1, 20))
        self.assertFalse(estaEnRango(-1, 1, 20))
        self.assertFalse(estaEnRango(20.01, 1, 20))

    def test_rango_invertido(self):
        self.assertFalse(estaEnRango(10, 20, 1))
        self.assertFalse(estaEnRango(5, 10, 5))

    def test_booleanos_rechazados(self):
        self.assertFalse(estaEnRango(True, 1, 20))
        self.assertFalse(estaEnRango(False, 0, 20))
        self.assertFalse(estaEnRango(1, False, True))

    def test_tipos_no_numericos(self):
        self.assertFalse(estaEnRango("10", 1, 20))
        self.assertFalse(estaEnRango(None, 1, 20))
        self.assertFalse(estaEnRango([10], 1, 20))
        self.assertFalse(estaEnRango(10, "1", 20))
        self.assertFalse(estaEnRango(10, 1, None))


class TestEstaEnLista(unittest.TestCase):
    def setUp(self):
        self.lista_ejercicio = [6, 14, 11, 3, 2, 1, 15, 19]

    def test_elementos_presentes(self):
        self.assertTrue(estaEnLista(6, self.lista_ejercicio))
        self.assertTrue(estaEnLista(1, self.lista_ejercicio))
        self.assertTrue(estaEnLista(19, self.lista_ejercicio))
        self.assertTrue(estaEnLista(15, self.lista_ejercicio))

    def test_elementos_ausentes(self):
        self.assertFalse(estaEnLista(0, self.lista_ejercicio))
        self.assertFalse(estaEnLista(4, self.lista_ejercicio))
        self.assertFalse(estaEnLista(20, self.lista_ejercicio))
        self.assertFalse(estaEnLista(-6, self.lista_ejercicio))

    def test_lista_vacia_y_otras_colecciones(self):
        self.assertFalse(estaEnLista(6, []))
        self.assertTrue(estaEnLista(3, (1, 2, 3)))
        self.assertTrue(estaEnLista(3, {1, 2, 3}))

    def test_booleanos_no_confundidos_con_enteros(self):
        self.assertFalse(estaEnLista(True, [1, 6, 14]))
        self.assertFalse(estaEnLista(False, [0, 1, 2]))
        self.assertFalse(estaEnLista(1, [True, False]))
        self.assertTrue(estaEnLista(True, [True, False]))

    def test_tipos_invalidos(self):
        self.assertFalse(estaEnLista("6", self.lista_ejercicio))
        self.assertFalse(estaEnLista(None, self.lista_ejercicio))
        self.assertFalse(estaEnLista(6, None))
        self.assertFalse(estaEnLista(6, 61411))
        self.assertFalse(estaEnLista("a", "abc"))


if __name__ == "__main__":
    unittest.main()