import unittest
from Calculator import Calculator  

class TestCalculator(unittest.TestCase):
    def test_add(self) -> None:
        calculator = Calculator()
        calculator.add(3)
        calculator.add(4)
        self.assertEqual(calculator.memory, 7)  

    def test_subtract(self) -> None:
        calculator = Calculator()
        calculator.add(7)
        calculator.subtract(4)
        self.assertEqual(calculator.memory, 3)  

    def test_multiply(self) -> None:
        calculator = Calculator()
        calculator.add(2)
        calculator.multiply(3)
        self.assertEqual(calculator.memory, 6) 

    def test_divide(self) -> None:
        calculator = Calculator()
        calculator.add(10)
        calculator.divide(2)
        self.assertEqual(calculator.memory, 5)  

    def test_nth_root(self) -> None:
        calculator = Calculator()
        calculator.add(8)
        calculator.nth_root(3)  
        self.assertAlmostEqual(calculator.memory, 2.0)  

    def test_divide_by_zero(self) -> None:
        calculator = Calculator()
        calculator.add(2)
        with self.assertRaises(ValueError):
            calculator.divide(0)  

if __name__ == "__main__":
    unittest.main(verbosity=2)
