#!/bin/bash
# Day 4 レッスン: ビルドスクリプト

echo "=================================="
echo "  Build Script - Day 4"
echo "=================================="
echo ""

echo "[1/3] Running tests..."
python -m unittest test_calculator.py -q
if [ $? -eq 0 ]; then
    echo "[OK] All tests passed!"
else
    echo "[FAIL] Tests failed!"
    exit 1
fi
echo ""

echo "[2/3] Checking calculator..."
python calculator.py 10 + 5 > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "[OK] Calculator works!"
else
    echo "[FAIL] Calculator failed!"
    exit 1
fi
echo ""

echo "[3/3] Generating stats..."
python colorful_stats.py > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "[OK] Stats generated!"
else
    echo "[FAIL] Stats failed!"
    exit 1
fi
echo ""

echo "=================================="
echo "[SUCCESS] Build complete!"
echo "=================================="
