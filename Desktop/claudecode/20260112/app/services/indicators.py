"""
テクニカル指標を計算するサービス
"""
import pandas as pd
import numpy as np


class TechnicalIndicators:
    """テクニカル指標計算クラス"""

    @staticmethod
    def calculate_sma(data: pd.DataFrame, period: int, column: str = 'Close') -> pd.Series:
        """
        単純移動平均 (Simple Moving Average) を計算

        Args:
            data: 株価データ
            period: 期間
            column: 計算対象のカラム名

        Returns:
            pd.Series: SMA
        """
        return data[column].rolling(window=period).mean()

    @staticmethod
    def calculate_ema(data: pd.DataFrame, period: int, column: str = 'Close') -> pd.Series:
        """
        指数移動平均 (Exponential Moving Average) を計算

        Args:
            data: 株価データ
            period: 期間
            column: 計算対象のカラム名

        Returns:
            pd.Series: EMA
        """
        return data[column].ewm(span=period, adjust=False).mean()

    @staticmethod
    def calculate_rsi(data: pd.DataFrame, period: int = 14, column: str = 'Close') -> pd.Series:
        """
        RSI (Relative Strength Index) を計算

        Args:
            data: 株価データ
            period: 期間 (デフォルト: 14)
            column: 計算対象のカラム名

        Returns:
            pd.Series: RSI
        """
        delta = data[column].diff()

        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)

        avg_gain = gain.rolling(window=period).mean()
        avg_loss = loss.rolling(window=period).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))

        return rsi

    @staticmethod
    def calculate_macd(
        data: pd.DataFrame,
        fast_period: int = 12,
        slow_period: int = 26,
        signal_period: int = 9,
        column: str = 'Close'
    ) -> tuple:
        """
        MACD (Moving Average Convergence Divergence) を計算

        Args:
            data: 株価データ
            fast_period: 短期EMAの期間
            slow_period: 長期EMAの期間
            signal_period: シグナルラインの期間
            column: 計算対象のカラム名

        Returns:
            tuple: (MACD, Signal, Histogram)
        """
        ema_fast = data[column].ewm(span=fast_period, adjust=False).mean()
        ema_slow = data[column].ewm(span=slow_period, adjust=False).mean()

        macd_line = ema_fast - ema_slow
        signal_line = macd_line.ewm(span=signal_period, adjust=False).mean()
        histogram = macd_line - signal_line

        return macd_line, signal_line, histogram

    @staticmethod
    def calculate_bollinger_bands(
        data: pd.DataFrame,
        period: int = 20,
        std_dev: float = 2.0,
        column: str = 'Close'
    ) -> tuple:
        """
        ボリンジャーバンドを計算

        Args:
            data: 株価データ
            period: 期間
            std_dev: 標準偏差の倍数
            column: 計算対象のカラム名

        Returns:
            tuple: (Upper Band, Middle Band, Lower Band)
        """
        middle_band = data[column].rolling(window=period).mean()
        std = data[column].rolling(window=period).std()

        upper_band = middle_band + (std * std_dev)
        lower_band = middle_band - (std * std_dev)

        return upper_band, middle_band, lower_band

    @staticmethod
    def calculate_atr(data: pd.DataFrame, period: int = 14) -> pd.Series:
        """
        ATR (Average True Range) を計算

        Args:
            data: 株価データ
            period: 期間

        Returns:
            pd.Series: ATR
        """
        high_low = data['High'] - data['Low']
        high_close = np.abs(data['High'] - data['Close'].shift())
        low_close = np.abs(data['Low'] - data['Close'].shift())

        true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        atr = true_range.rolling(window=period).mean()

        return atr

    @staticmethod
    def calculate_stochastic(
        data: pd.DataFrame,
        k_period: int = 14,
        d_period: int = 3
    ) -> tuple:
        """
        ストキャスティクスを計算

        Args:
            data: 株価データ
            k_period: %Kの期間
            d_period: %Dの期間

        Returns:
            tuple: (%K, %D)
        """
        low_min = data['Low'].rolling(window=k_period).min()
        high_max = data['High'].rolling(window=k_period).max()

        k = 100 * ((data['Close'] - low_min) / (high_max - low_min))
        d = k.rolling(window=d_period).mean()

        return k, d

    @staticmethod
    def add_all_indicators(
        data: pd.DataFrame,
        sma_periods: list = [5, 25, 75],
        ema_periods: list = [12, 26],
        rsi_period: int = 14,
        bb_period: int = 20,
        atr_period: int = 14
    ) -> pd.DataFrame:
        """
        データフレームに全ての指標を追加

        Args:
            data: 株価データ
            sma_periods: SMAの期間リスト
            ema_periods: EMAの期間リスト
            rsi_period: RSIの期間
            bb_period: ボリンジャーバンドの期間
            atr_period: ATRの期間

        Returns:
            pd.DataFrame: 指標を追加したデータフレーム
        """
        df = data.copy()

        # SMA
        for period in sma_periods:
            df[f'SMA_{period}'] = TechnicalIndicators.calculate_sma(df, period)

        # EMA
        for period in ema_periods:
            df[f'EMA_{period}'] = TechnicalIndicators.calculate_ema(df, period)

        # RSI
        df['RSI'] = TechnicalIndicators.calculate_rsi(df, rsi_period)

        # MACD
        macd, signal, histogram = TechnicalIndicators.calculate_macd(df)
        df['MACD'] = macd
        df['MACD_Signal'] = signal
        df['MACD_Histogram'] = histogram

        # ボリンジャーバンド
        upper, middle, lower = TechnicalIndicators.calculate_bollinger_bands(df, bb_period)
        df['BB_Upper'] = upper
        df['BB_Middle'] = middle
        df['BB_Lower'] = lower

        # ATR
        df['ATR'] = TechnicalIndicators.calculate_atr(df, atr_period)

        # ストキャスティクス
        k, d = TechnicalIndicators.calculate_stochastic(df)
        df['Stoch_K'] = k
        df['Stoch_D'] = d

        return df
