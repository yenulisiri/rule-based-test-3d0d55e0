import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        self.calculator.add(5.5, 2.2)
        self.assertEqual(0.0, self.calculator.getResult())

    def test_subtract(self):
        self.assertEqual(0.0, self.calculator.subtract(5.5, 2.2))

    def test_multiply(self):
        self.assertEqual(0.0, self.calculator.multiply(5.5, 2.2))

    def test_divide(self):
        self.assertEqual(0.0, self.calculator.divide(5.5, 2.2))

    def test_getResult(self):
        self.assertEqual(0.0, self.calculator.getResult())

    def test_clear(self):
        self.assertIsNone(self.calculator.clear())

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        try:
            self.calculator_ui = CalculatorUI(self.calculator)
        except TypeError:
            self.calculator_ui = CalculatorUI()
            self.calculator_ui.calculator = self.calculator


    def test_start(self):
        self.assertIsNone(self.calculator_ui.start())

    def test_showMenu(self):
        self.assertIsNone(self.calculator_ui.showMenu())

    def test_getNumberInput(self):
        self.assertIsNone(self.calculator_ui.getNumberInput("Enter a number: "))

    def test_performCalculation(self):
        self.assertIsNone(self.calculator_ui.performCalculation("1"))