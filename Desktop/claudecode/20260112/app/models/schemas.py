"""
Pydanticモデル定義
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class BacktestRequest(BaseModel):
    """バックテストリクエスト"""
    ticker: str = Field(..., description="銘柄コード (例: 7203.T)")
    strategy: str = Field(..., description="戦略名 (ma_cross, rsi, combined)")
    start_date: Optional[str] = Field(None, description="開始日 (YYYY-MM-DD)")
    end_date: Optional[str] = Field(None, description="終了日 (YYYY-MM-DD)")
    initial_capital: Optional[float] = Field(1000000.0, description="初期資金")

    # 移動平均戦略パラメータ
    ma_short_period: Optional[int] = Field(5, description="短期移動平均期間")
    ma_long_period: Optional[int] = Field(25, description="長期移動平均期間")

    # RSI戦略パラメータ
    rsi_period: Optional[int] = Field(14, description="RSI期間")
    rsi_oversold: Optional[int] = Field(30, description="RSI売られすぎ閾値")
    rsi_overbought: Optional[int] = Field(70, description="RSI買われすぎ閾値")

    class Config:
        json_schema_extra = {
            "example": {
                "ticker": "7203.T",
                "strategy": "ma_cross",
                "ma_short_period": 5,
                "ma_long_period": 25
            }
        }


class Trade(BaseModel):
    """取引記録"""
    date: str
    action: str
    price: float
    shares: int
    capital: float


class EquityCurve(BaseModel):
    """資産曲線ポイント"""
    date: str
    value: float


class BacktestMetrics(BaseModel):
    """バックテスト結果メトリクス"""
    total_return: float = Field(..., description="総リターン (%)")
    annual_return: float = Field(..., description="年率リターン (%)")
    final_value: float = Field(..., description="最終資産額")
    total_trades: int = Field(..., description="総取引回数")
    winning_trades: int = Field(..., description="勝ちトレード数")
    losing_trades: int = Field(..., description="負けトレード数")
    win_rate: float = Field(..., description="勝率 (%)")
    avg_profit: float = Field(..., description="平均利益")
    avg_loss: float = Field(..., description="平均損失")
    profit_factor: float = Field(..., description="プロフィットファクター")
    max_drawdown: float = Field(..., description="最大ドローダウン (%)")
    sharpe_ratio: float = Field(..., description="シャープレシオ")


class BacktestResult(BaseModel):
    """バックテスト結果"""
    ticker: str
    strategy: str
    metrics: BacktestMetrics
    trades: List[Trade]
    equity_curve: List[EquityCurve]


class ErrorResponse(BaseModel):
    """エラーレスポンス"""
    error: str
    detail: Optional[str] = None
