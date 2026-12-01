# teste-calculadora.py
"""Testes da calculadora com confirmação de cada cenário validado."""
import unittest
from calculadora import soma, subtrai, multiplica, divide


class TestCalculadora(unittest.TestCase):
    def conferir_casos(self, operacao, casos):
        for a, b, esperado in casos:
            with self.subTest(operacao=operacao.__name__, a=a, b=b):
                resultado = operacao(a, b)
                self.assertEqual(resultado, esperado)
                print(f"[OK] {operacao.__name__}({a}, {b}) = {resultado}",
                      flush=True)

    def test_soma(self):
        self.conferir_casos(soma, [(1, 2, 3), (-1, 1, 0), (-1, -1, -2)])

    def test_subtrai(self):
        self.conferir_casos(subtrai, [(10, 5, 5), (-1, -1, 0), (0, 1, -1)])

    def test_multiplica(self):
        self.conferir_casos(multiplica, [(3, 7, 21), (-1, 1, -1), (0, 10, 0)])

    def test_divide(self):
        self.conferir_casos(divide, [(10, 2, 5), (-10, 2, -5)])
        with self.assertRaisesRegex(ValueError, r"^Não é possível dividir por zero\.$"):
            divide(10, 0)
        print("[OK] divide(10, 0) gerou ValueError: Não é possível dividir por zero.",
              flush=True)


if __name__ == "__main__":
    unittest.main(verbosity=0)
