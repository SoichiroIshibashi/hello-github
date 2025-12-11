#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 4 レッスン: 長時間タスクのシミュレーション
バックグラウンド実行のデモ用
"""

import time
import sys


def long_calculation():
    """時間のかかる計算のシミュレーション"""
    print("[INFO] 長時間計算を開始します...")

    total = 0
    for i in range(1, 11):
        print(f"[{i}/10] 処理中...", flush=True)
        time.sleep(0.5)  # 0.5秒待機
        total += i * i

    print(f"[DONE] 計算完了! 結果: {total}")
    return total


if __name__ == "__main__":
    result = long_calculation()
    print(f"[SUCCESS] タスクが完了しました: {result}")
