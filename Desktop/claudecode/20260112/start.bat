@echo off
echo ====================================
echo 日本株バックテストシステム 起動中...
echo ====================================
echo.

REM 仮想環境があるか確認
if not exist "venv\" (
    echo 仮想環境が見つかりません。作成します...
    python -m venv venv
    echo.
)

REM 仮想環境を有効化
echo 仮想環境を有効化中...
call venv\Scripts\activate.bat

REM 依存関係をインストール（初回のみ）
if not exist "venv\installed.flag" (
    echo 依存関係をインストール中... (初回のみ、時間がかかります)
    pip install fastapi uvicorn yfinance pandas numpy plotly jinja2 python-multipart pydantic pydantic-settings pandas-ta
    echo. > venv\installed.flag
    echo インストール完了！
    echo.
)

REM サーバー起動
echo サーバーを起動中...
echo ブラウザで http://localhost:8000 を開いてください
echo 停止するには Ctrl+C を押してください
echo.
echo ====================================
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
