"""
バックテストエンジン
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from datetime import datetime

from app.services.indicators import TechnicalIndicators


class BacktestEngine:
    """バックテストエンジンクラス"""

    def __init__(
        self,
        data: pd.DataFrame,
        strategy: str,
        params: dict,
        initial_capital: float = 1000000.0  # 初期資金100万円
    ):
        """
        Args:
            data: 株価データ
            strategy: 戦略名 ('ma_cross', 'rsi', 'combined')
            params: 戦略パラメータ
            initial_capital: 初期資金
        """
        self.data = data.copy()
        self.strategy = strategy
        self.params = params
        self.initial_capital = initial_capital
        self.results = None

    def generate_signals(self) -> pd.DataFrame:
        """
        戦略に基づいて売買シグナルを生成

        Returns:
            pd.DataFrame: シグナルを含むデータフレーム
        """
        df = self.data.copy()

        if self.strategy == 'ma_cross':
            df = self._ma_cross_signals(df)
        elif self.strategy == 'rsi':
            df = self._rsi_signals(df)
        elif self.strategy == 'combined':
            df = self._combined_signals(df)
        else:
            raise ValueError(f"Unknown strategy: {self.strategy}")

        return df

    def _ma_cross_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """移動平均クロス戦略のシグナル生成"""
        short_period = self.params.get('ma_short_period', 5)
        long_period = self.params.get('ma_long_period', 25)

        # 移動平均を計算
        df['MA_Short'] = TechnicalIndicators.calculate_sma(df, short_period)
        df['MA_Long'] = TechnicalIndicators.calculate_sma(df, long_period)

        # シグナル生成
        df['Signal'] = 0
        df.loc[df['MA_Short'] > df['MA_Long'], 'Signal'] = 1  # 買いシグナル
        df.loc[df['MA_Short'] < df['MA_Long'], 'Signal'] = -1  # 売りシグナル

        # ポジション変化を検出
        df['Position'] = df['Signal'].diff()

        return df

    def _rsi_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """RSI戦略のシグナル生成"""
        rsi_period = self.params.get('rsi_period', 14)
        oversold = self.params.get('rsi_oversold', 30)
        overbought = self.params.get('rsi_overbought', 70)

        # RSIを計算
        df['RSI'] = TechnicalIndicators.calculate_rsi(df, rsi_period)

        # シグナル生成
        df['Signal'] = 0
        df.loc[df['RSI'] < oversold, 'Signal'] = 1  # 買いシグナル (売られすぎ)
        df.loc[df['RSI'] > overbought, 'Signal'] = -1  # 売りシグナル (買われすぎ)

        # ポジション変化を検出
        df['Position'] = df['Signal'].diff()

        return df

    def _combined_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        """複合戦略のシグナル生成 (MA + RSI)"""
        short_period = self.params.get('ma_short_period', 5)
        long_period = self.params.get('ma_long_period', 25)
        rsi_period = self.params.get('rsi_period', 14)
        oversold = self.params.get('rsi_oversold', 30)
        overbought = self.params.get('rsi_overbought', 70)

        # 移動平均を計算
        df['MA_Short'] = TechnicalIndicators.calculate_sma(df, short_period)
        df['MA_Long'] = TechnicalIndicators.calculate_sma(df, long_period)

        # RSIを計算
        df['RSI'] = TechnicalIndicators.calculate_rsi(df, rsi_period)

        # 複合シグナル生成
        df['Signal'] = 0

        # 買いシグナル: 短期MA > 長期MA AND RSI < oversold
        buy_condition = (df['MA_Short'] > df['MA_Long']) & (df['RSI'] < oversold)
        df.loc[buy_condition, 'Signal'] = 1

        # 売りシグナル: 短期MA < 長期MA OR RSI > overbought
        sell_condition = (df['MA_Short'] < df['MA_Long']) | (df['RSI'] > overbought)
        df.loc[sell_condition, 'Signal'] = -1

        # ポジション変化を検出
        df['Position'] = df['Signal'].diff()

        return df

    def execute_backtest(self) -> dict:
        """
        バックテストを実行

        Returns:
            dict: バックテスト結果
        """
        df = self.generate_signals()

        # 取引の実行
        capital = self.initial_capital
        position = 0  # 保有株数
        trades = []
        equity_curve = []

        for idx, row in df.iterrows():
            # ポジション変化がある場合
            if row['Position'] == 2:  # 買いシグナル (0 -> 1)
                # 全資金で購入
                shares = capital // row['Close']
                if shares > 0:
                    position = shares
                    cost = shares * row['Close']
                    capital -= cost

                    trades.append({
                        'date': idx,
                        'action': 'BUY',
                        'price': row['Close'],
                        'shares': shares,
                        'capital': capital
                    })

            elif row['Position'] == -2:  # 売りシグナル (1 -> -1 or 0)
                # 全て売却
                if position > 0:
                    revenue = position * row['Close']
                    capital += revenue

                    trades.append({
                        'date': idx,
                        'action': 'SELL',
                        'price': row['Close'],
                        'shares': position,
                        'capital': capital
                    })

                    position = 0

            # 資産価値を記録
            total_value = capital + (position * row['Close'] if position > 0 else 0)
            equity_curve.append({
                'date': idx,
                'value': total_value
            })

        # 最終的にポジションがある場合は清算
        if position > 0:
            last_price = df.iloc[-1]['Close']
            capital += position * last_price
            trades.append({
                'date': df.index[-1],
                'action': 'SELL',
                'price': last_price,
                'shares': position,
                'capital': capital
            })

        # メトリクスを計算
        metrics = self.calculate_metrics(equity_curve, trades)

        self.results = {
            'metrics': metrics,
            'trades': trades,
            'equity_curve': equity_curve,
            'data': df
        }

        return self.results

    def calculate_metrics(self, equity_curve: List[dict], trades: List[dict]) -> dict:
        """
        パフォーマンスメトリクスを計算

        Args:
            equity_curve: 資産曲線
            trades: 取引履歴

        Returns:
            dict: 各種メトリクス
        """
        if not equity_curve:
            return {}

        equity_df = pd.DataFrame(equity_curve)
        final_value = equity_df.iloc[-1]['value']

        # 総リターン
        total_return = ((final_value - self.initial_capital) / self.initial_capital) * 100

        # 勝率の計算
        winning_trades = 0
        losing_trades = 0
        total_profit = 0
        total_loss = 0

        buy_price = None
        for trade in trades:
            if trade['action'] == 'BUY':
                buy_price = trade['price']
            elif trade['action'] == 'SELL' and buy_price is not None:
                profit = (trade['price'] - buy_price) * trade['shares']
                if profit > 0:
                    winning_trades += 1
                    total_profit += profit
                else:
                    losing_trades += 1
                    total_loss += abs(profit)

        total_trades = winning_trades + losing_trades
        win_rate = (winning_trades / total_trades * 100) if total_trades > 0 else 0

        # 平均利益/損失
        avg_profit = total_profit / winning_trades if winning_trades > 0 else 0
        avg_loss = total_loss / losing_trades if losing_trades > 0 else 0

        # プロフィットファクター
        profit_factor = total_profit / total_loss if total_loss > 0 else 0

        # 最大ドローダウン
        equity_values = equity_df['value'].values
        peak = np.maximum.accumulate(equity_values)
        drawdown = (peak - equity_values) / peak * 100
        max_drawdown = np.max(drawdown) if len(drawdown) > 0 else 0

        # シャープレシオ (簡易版)
        returns = equity_df['value'].pct_change().dropna()
        sharpe_ratio = (returns.mean() / returns.std() * np.sqrt(252)) if len(returns) > 1 and returns.std() > 0 else 0

        # 年率リターン (簡易版)
        days = len(equity_df)
        years = days / 252  # 営業日ベース
        annual_return = (((final_value / self.initial_capital) ** (1 / years)) - 1) * 100 if years > 0 else 0

        return {
            'total_return': round(total_return, 2),
            'annual_return': round(annual_return, 2),
            'final_value': round(final_value, 2),
            'total_trades': total_trades,
            'winning_trades': winning_trades,
            'losing_trades': losing_trades,
            'win_rate': round(win_rate, 2),
            'avg_profit': round(avg_profit, 2),
            'avg_loss': round(avg_loss, 2),
            'profit_factor': round(profit_factor, 2),
            'max_drawdown': round(max_drawdown, 2),
            'sharpe_ratio': round(sharpe_ratio, 2)
        }
