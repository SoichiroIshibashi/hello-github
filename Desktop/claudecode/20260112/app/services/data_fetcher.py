"""
Yahoo Financeから株価データを取得するサービス
"""
from datetime import datetime, timedelta
from typing import Optional
import pandas as pd
import yfinance as yf
from functools import lru_cache


class DataFetcher:
    """株価データ取得クラス"""

    @staticmethod
    def validate_ticker(ticker: str) -> bool:
        """
        銘柄コードの妥当性を検証

        Args:
            ticker: 銘柄コード (例: "7203.T")

        Returns:
            bool: 妥当な場合True
        """
        if not ticker:
            return False

        # 日本株の場合、.Tで終わることを推奨
        # ただし、柔軟に対応できるようにする
        return True

    @staticmethod
    @lru_cache(maxsize=32)
    def fetch_stock_data(
        ticker: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Yahoo Financeから株価データを取得

        Args:
            ticker: 銘柄コード (例: "7203.T")
            start_date: 開始日 (YYYY-MM-DD形式)、Noneの場合は5年前
            end_date: 終了日 (YYYY-MM-DD形式)、Noneの場合は今日

        Returns:
            pd.DataFrame: 株価データ (Date, Open, High, Low, Close, Volume)

        Raises:
            ValueError: データ取得に失敗した場合
        """
        if not DataFetcher.validate_ticker(ticker):
            raise ValueError(f"Invalid ticker: {ticker}")

        # デフォルトの日付設定
        if end_date is None:
            end_date = datetime.now().strftime("%Y-%m-%d")

        if start_date is None:
            start = datetime.now() - timedelta(days=365 * 5)  # 5年前
            start_date = start.strftime("%Y-%m-%d")

        try:
            # yfinanceでデータ取得
            stock = yf.Ticker(ticker)
            df = stock.history(start=start_date, end=end_date)

            if df.empty:
                raise ValueError(f"No data found for ticker: {ticker}")

            # カラム名を統一
            df = df.reset_index()
            df.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume',
                         'Dividends', 'Stock Splits']

            # 不要なカラムを削除
            df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]

            # インデックスをDateに設定
            df.set_index('Date', inplace=True)

            return df

        except Exception as e:
            raise ValueError(f"Failed to fetch data for {ticker}: {str(e)}")

    @staticmethod
    def get_stock_info(ticker: str) -> dict:
        """
        銘柄の基本情報を取得

        Args:
            ticker: 銘柄コード

        Returns:
            dict: 銘柄情報
        """
        try:
            stock = yf.Ticker(ticker)
            info = stock.info

            return {
                'name': info.get('longName', ticker),
                'sector': info.get('sector', 'N/A'),
                'industry': info.get('industry', 'N/A'),
                'currency': info.get('currency', 'JPY'),
            }
        except Exception:
            return {
                'name': ticker,
                'sector': 'N/A',
                'industry': 'N/A',
                'currency': 'JPY',
            }
