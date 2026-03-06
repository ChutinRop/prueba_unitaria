import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        # Este método se ejecuta antes de cada prueba
        self.calc = Calculator()

    def test_add(self):
        # Prueba la suma
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)

    def test_subtract(self):
        # Prueba la resta
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(-1, -1), 0)

    def test_multiply(self):
        # Prueba la multiplicación
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(0, 5), 0)

    def test_divide(self):
        # Prueba la división
        self.assertEqual(self.calc.divide(10, 2), 5)
        # Verifica que lance un error al dividir por cero
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

if __name__ == '__main__':
    unittest.main()
