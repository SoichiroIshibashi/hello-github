#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 1 レッスン: テスト版の挨拶プログラム
自動実行できるバージョン（Windows対応）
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

    # テスト用の名前
    test_names = ["太郎", "花子", "あなた"]

    for name in test_names:
        greeting = greet(name)
        print(f"[OK] {greeting}")

    print(f"\n[SUCCESS] 今日から30日間、一緒に学んでいきましょう！")
    print(f"[INFO] 次は Day 2: ファイル操作の基本 です！")
    print()


if __name__ == "__main__":
    main()
