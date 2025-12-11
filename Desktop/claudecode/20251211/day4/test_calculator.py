#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 4 レッスン: 電卓のユニットテスト
pytestを使ったテスト実践
"""

import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """電卓のテストクラス"""

    def setUp(self):
        """各テストの前に実行"""
        self.calc = Calculator()

    def test_add(self):
        """加算のテスト"""
        self.assertEqual(self.calc.add(10, 5), 15)
        self.assertEqual(self.calc.add(-5, 5), 0)
        self.assertEqual(self.calc.add(0, 0), 0)

    def test_subtract(self):
        """減算のテスト"""
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(5, 10), -5)
        self.assertEqual(self.calc.subtract(0, 0), 0)

    def test_multiply(self):
        """乗算のテスト"""
        self.assertEqual(self.calc.multiply(10, 5), 50)
        self.assertEqual(self.calc.multiply(-5, 5), -25)
        self.assertEqual(self.calc.multiply(0, 100), 0)

    def test_divide(self):
        """除算のテスト"""
        self.assertEqual(self.calc.divide(10, 5), 2.0)
        self.assertEqual(self.calc.divide(5, 2), 2.5)
        self.assertEqual(self.calc.divide(0, 5), 0.0)

    def test_divide_by_zero(self):
        """ゼロ除算のテスト"""
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

    def test_power(self):
        """累乗のテスト"""
        self.assertEqual(self.calc.power(2, 3), 8)
        self.assertEqual(self.calc.power(10, 2), 100)
        self.assertEqual(self.calc.power(5, 0), 1)


if __name__ == "__main__":
    unittest.main()
