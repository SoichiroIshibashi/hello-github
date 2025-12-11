#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 4 レッスン: 電卓アプリケーション
Bashツールの実践用サンプル

更新履歴:
- 2025/12/11: Day 5でGitの練習用に編集
"""

import sys


class Calculator:
    """シンプルな電卓クラス"""

    def add(self, a, b):
        """足し算"""
        return a + b

    def subtract(self, a, b):
        """引き算"""
        return a - b

    def multiply(self, a, b):
        """掛け算"""
        return a * b

    def divide(self, a, b):
        """割り算"""
        if b == 0:
            raise ValueError("Division by zero")
        return a / b

    def power(self, a, b):
        """累乗"""
        return a ** b


def main():
    """メイン関数"""
    calc = Calculator()

    print("=" * 50)
    print("  電卓アプリ - Day 4 レッスン")
    print("=" * 50)
    print()

    # 基本的な計算のデモ
    print("[加算] 10 + 5 =", calc.add(10, 5))
    print("[減算] 10 - 5 =", calc.subtract(10, 5))
    print("[乗算] 10 * 5 =", calc.multiply(10, 5))
    print("[除算] 10 / 5 =", calc.divide(10, 5))
    print("[累乗] 2 ** 8 =", calc.power(2, 8))
    print()

    # コマンドライン引数での計算
    if len(sys.argv) == 4:
        a = float(sys.argv[1])
        op = sys.argv[2]
        b = float(sys.argv[3])

        print(f"[コマンドライン計算] {a} {op} {b} = ", end="")

        if op == "+":
            print(calc.add(a, b))
        elif op == "-":
            print(calc.subtract(a, b))
        elif op == "*":
            print(calc.multiply(a, b))
        elif op == "/":
            print(calc.divide(a, b))
        elif op == "**":
            print(calc.power(a, b))
        else:
            print(f"[ERROR] 未知の演算子: {op}")
    else:
        print("[INFO] コマンドライン引数で計算も可能:")
        print("       python calculator.py 10 + 5")


if __name__ == "__main__":
    main()
