import unittest
from Calculator import Calculator  

class TestCalculator(unittest.TestCase):
    def test_add(self) -> None:
        calculator = Calculator()
        result = calculator.add(3, 4)
        self.assertEqual(result, 7)  

    def test_subtract(self) -> None:
        calculator = Calculator()
        result = calculator.subtract(7, 4)
        self.assertEqual(result, 3)  

    def test_multiply(self) -> None:
        calculator = Calculator()
        result = calculator.multiply(2, 3)
        self.assertEqual(result, 6) 

    def test_divide(self) -> None:
        calculator = Calculator()
        result = calculator.divide(10, 2)
        self.assertEqual(result, 5)  

    def test_nth_root(self) -> None:
        calculator = Calculator()
        result = calculator.nth_root(8, 3)  
        self.assertAlmostEqual(result, 2.0)  

    def test_divide_by_zero(self) -> None:
        calculator = Calculator()
        with self.assertRaises(ValueError):
            calculator.divide(2, 0)  

if __name__ == "__main__":
    unittest.main(verbosity=2)