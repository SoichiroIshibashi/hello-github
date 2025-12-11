#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 1 レッスン: 最初のPythonプログラム
シンプルな挨拶プログラム
"""

def greet(name):
    """
    指定された名前で挨拶を返す関数

    Args:
        name (str): 挨拶する相手の名前

    Returns:
        str: 挨拶メッセージ
    """
    return f"こんにちは、{name}さん！Claude Codeへようこそ！"


def main():
    """メイン関数"""
    print("=" * 50)
    print("  Claude Code Day 1 レッスン")
    print("=" * 50)
    print()

    # ユーザーから名前を入力
    name = input("あなたの名前を入力してください: ")

    # 挨拶を表示
    greeting = greet(name)
    print(f"\n{greeting}")
    print(f"\n今日から30日間、一緒に学んでいきましょう！")
    print()


if __name__ == "__main__":
    main()
