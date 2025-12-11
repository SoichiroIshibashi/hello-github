#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 4 レッスン: カラフルな統計表示
coloramaパッケージを使った実践
"""

from colorama import Fore, Back, Style, init
import os
import sys

# coloramaの初期化（Windows対応）
init(autoreset=True)


def print_header(text):
    """ヘッダーを表示"""
    print()
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + f"  {text}")
    print(Fore.CYAN + "=" * 60)
    print()


def print_success(text):
    """成功メッセージ"""
    print(Fore.GREEN + "[SUCCESS] " + text)


def print_error(text):
    """エラーメッセージ"""
    print(Fore.RED + "[ERROR] " + text)


def print_info(text):
    """情報メッセージ"""
    print(Fore.BLUE + "[INFO] " + text)


def print_warning(text):
    """警告メッセージ"""
    print(Fore.YELLOW + "[WARNING] " + text)


def show_project_stats():
    """プロジェクトの統計を表示"""
    print_header("Claude Code 学習プロジェクト - 統計情報")

    # Day別のファイル数を計算
    days = ['day1', 'day2', 'day3', 'day4']
    total_files = 0

    for day in days:
        day_path = f"../{day}"
        if os.path.exists(day_path):
            files = [f for f in os.listdir(day_path) if f.endswith('.py')]
            file_count = len(files)
            total_files += file_count

            if file_count > 0:
                print_success(f"{day}: {file_count} Python files")
            else:
                print_warning(f"{day}: No Python files")
        else:
            print_error(f"{day}: Directory not found")

    print()
    print(Fore.MAGENTA + Style.BRIGHT + f"[TOTAL] {total_files} Python files")
    print()


def show_calculator_demo():
    """電卓デモの結果を表示"""
    print_header("電卓デモ")

    from calculator import Calculator
    calc = Calculator()

    results = [
        ("10 + 5", calc.add(10, 5)),
        ("10 - 5", calc.subtract(10, 5)),
        ("10 * 5", calc.multiply(10, 5)),
        ("10 / 5", calc.divide(10, 5)),
        ("2 ** 8", calc.power(2, 8)),
    ]

    for expr, result in results:
        print(Fore.CYAN + f"{expr:12} = " + Fore.GREEN + Style.BRIGHT + str(result))

    print()


def main():
    """メイン関数"""
    print_info("Coloramaパッケージを使用中...")
    print_success("カラー出力が有効です！")
    print()

    show_project_stats()
    show_calculator_demo()

    print_header("Day 4 レッスン完了")
    print_success("Bashツールとパッケージ管理をマスターしました！")
    print()


if __name__ == "__main__":
    main()
