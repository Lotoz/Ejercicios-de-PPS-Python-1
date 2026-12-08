import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.modulo1.funciones import binarioADecimal, esBinario


class TestEsBinario(unittest.TestCase):
    def test_cadenas_binarias_validas(self):
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("1"))
        self.assertTrue(esBinario("1001"))
        self.assertTrue(esBinario("0000"))
        self.assertTrue(esBinario("11111111"))
        self.assertTrue(esBinario("10101010101010101010"))

    def test_caracteres_no_binarios(self):
        self.assertFalse(esBinario("Hola"))
        self.assertFalse(esBinario("102"))
        self.assertFalse(esBinario("10a1"))
        self.assertFalse(esBinario("0b101"))
        self.assertFalse(esBinario("-101"))
        self.assertFalse(esBinario("10.1"))

    def test_espacios_y_cadena_vacia(self):
        self.assertFalse(esBinario(""))
        self.assertFalse(esBinario("   "))
        self.assertFalse(esBinario(" 101"))
        self.assertFalse(esBinario("101 "))
        self.assertFalse(esBinario("10 1"))

    def test_tipos_no_validos(self):
        self.assertFalse(esBinario(None))
        self.assertFalse(esBinario(1001))
        self.assertFalse(esBinario(10.1))
        self.assertFalse(esBinario(True))
        self.assertFalse(esBinario(False))
        self.assertFalse(esBinario(["1", "0"]))
        self.assertFalse(esBinario({"1", "0"}))


class TestBinarioADecimal(unittest.TestCase):
    def test_conversiones_validas(self):
        self.assertEqual(binarioADecimal("0"), 0)
        self.assertEqual(binarioADecimal("1"), 1)
        self.assertEqual(binarioADecimal("1001"), 9)
        self.assertEqual(binarioADecimal("00101"), 5)
        self.assertEqual(binarioADecimal("11111111"), 255)

    def test_entradas_invalidas_lanzan_value_error(self):
        entradas_invalidas = ["", "   ", "Hola", "102", "-101", "0b101", None, 1001, True]
        for entrada in entradas_invalidas:
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    binarioADecimal(entrada)


if __name__ == "__main__":
    unittest.main()