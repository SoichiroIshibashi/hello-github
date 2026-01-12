"""
バックテスト関連のAPIエンドポイント
"""
from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from typing import Optional
import markdown

from app.services.data_fetcher import DataFetcher
from app.services.backtest_engine import BacktestEngine
from app.services.gemini_evaluator import GeminiEvaluator
from app.models.schemas import BacktestRequest

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """メインページを表示"""
    return templates.TemplateResponse("index.html", {"request": request})


@router.get("/tutorial", response_class=HTMLResponse)
async def tutorial(request: Request):
    """チュートリアルページを表示"""
    return templates.TemplateResponse("tutorial.html", {"request": request})


@router.post("/api/backtest", response_class=HTMLResponse)
async def run_backtest(
    request: Request,
    ticker: str = Form(...),
    strategy: str = Form(...),
    start_date: Optional[str] = Form(None),
    end_date: Optional[str] = Form(None),
    initial_capital: float = Form(1000000.0),
    ma_short_period: int = Form(5),
    ma_long_period: int = Form(25),
    rsi_period: int = Form(14),
    rsi_oversold: int = Form(30),
    rsi_overbought: int = Form(70)
):
    """
    バックテストを実行してHTMLレスポンスを返す
    """
    try:
        # データ取得
        data = DataFetcher.fetch_stock_data(ticker, start_date, end_date)

        # パラメータ設定
        params = {
            'ma_short_period': ma_short_period,
            'ma_long_period': ma_long_period,
            'rsi_period': rsi_period,
            'rsi_oversold': rsi_oversold,
            'rsi_overbought': rsi_overbought
        }

        # バックテスト実行
        engine = BacktestEngine(data, strategy, params, initial_capital)
        results = engine.execute_backtest()

        # チャート生成
        chart_html = generate_chart(results['data'], results['equity_curve'], ticker, strategy)

        # 取引履歴を整形
        trades_formatted = []
        for trade in results['trades']:
            trades_formatted.append({
                'date': trade['date'].strftime('%Y-%m-%d'),
                'action': trade['action'],
                'price': f"{trade['price']:,.0f}",
                'shares': f"{trade['shares']:,}",
                'capital': f"{trade['capital']:,.0f}"
            })

        # テンプレートに渡すデータ
        context = {
            "request": request,
            "ticker": ticker,
            "strategy": strategy,
            "metrics": results['metrics'],
            "trades": trades_formatted,
            "chart": chart_html
        }

        return templates.TemplateResponse("components/results.html", context)

    except ValueError as e:
        # エラーレスポンス
        return templates.TemplateResponse(
            "components/error.html",
            {"request": request, "error": str(e)}
        )
    except Exception as e:
        return templates.TemplateResponse(
            "components/error.html",
            {"request": request, "error": f"予期しないエラーが発生しました: {str(e)}"}
        )


@router.post("/api/evaluate", response_class=HTMLResponse)
async def evaluate_results(
    request: Request,
    ticker: str = Form(...),
    strategy: str = Form(...),
    total_return: float = Form(...),
    annual_return: float = Form(...),
    final_value: float = Form(...),
    total_trades: int = Form(...),
    winning_trades: int = Form(...),
    losing_trades: int = Form(...),
    win_rate: float = Form(...),
    avg_profit: float = Form(...),
    avg_loss: float = Form(...),
    profit_factor: float = Form(...),
    max_drawdown: float = Form(...),
    sharpe_ratio: float = Form(...)
):
    """
    Gemini APIを使用してバックテスト結果を評価
    """
    try:
        # メトリクスを辞書にまとめる
        metrics = {
            'total_return': total_return,
            'annual_return': annual_return,
            'final_value': final_value,
            'total_trades': total_trades,
            'winning_trades': winning_trades,
            'losing_trades': losing_trades,
            'win_rate': win_rate,
            'avg_profit': avg_profit,
            'avg_loss': avg_loss,
            'profit_factor': profit_factor,
            'max_drawdown': max_drawdown,
            'sharpe_ratio': sharpe_ratio
        }

        # Gemini評価を実行
        evaluator = GeminiEvaluator()
        evaluation = evaluator.evaluate_backtest_results(
            ticker=ticker,
            strategy=strategy,
            metrics=metrics,
            trades_count=total_trades
        )

        # MarkdownをHTMLに変換
        md = markdown.Markdown(extensions=['extra', 'codehilite', 'nl2br'])
        evaluation_html = md.convert(evaluation)

        # 評価結果をHTMLとして返す
        context = {
            "request": request,
            "evaluation": evaluation_html,
            "ticker": ticker,
            "strategy": strategy
        }

        return templates.TemplateResponse("components/evaluation.html", context)

    except Exception as e:
        return templates.TemplateResponse(
            "components/error.html",
            {"request": request, "error": f"評価の生成に失敗しました: {str(e)}"}
        )


def generate_chart(data: pd.DataFrame, equity_curve: list, ticker: str, strategy: str) -> str:
    """
    Plotlyチャートを生成

    Args:
        data: 株価データとシグナル
        equity_curve: 資産曲線
        ticker: 銘柄コード
        strategy: 戦略名

    Returns:
        str: HTML形式のチャート
    """
    # サブプロット作成 (価格チャートと資産曲線)
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.1,
        subplot_titles=(f'{ticker} - 価格チャート', '資産曲線'),
        row_heights=[0.6, 0.4]
    )

    # 価格チャート (ローソク足)
    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price'
        ),
        row=1, col=1
    )

    # 移動平均線を追加 (MA戦略の場合)
    if 'MA_Short' in data.columns:
        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data['MA_Short'],
                mode='lines',
                name=f'MA Short',
                line=dict(color='blue', width=1)
            ),
            row=1, col=1
        )

    if 'MA_Long' in data.columns:
        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data['MA_Long'],
                mode='lines',
                name=f'MA Long',
                line=dict(color='red', width=1)
            ),
            row=1, col=1
        )

    # 買いシグナルをマーク
    buy_signals = data[data['Position'] == 2]
    if not buy_signals.empty:
        fig.add_trace(
            go.Scatter(
                x=buy_signals.index,
                y=buy_signals['Close'],
                mode='markers',
                name='Buy',
                marker=dict(color='green', size=10, symbol='triangle-up')
            ),
            row=1, col=1
        )

    # 売りシグナルをマーク
    sell_signals = data[data['Position'] == -2]
    if not sell_signals.empty:
        fig.add_trace(
            go.Scatter(
                x=sell_signals.index,
                y=sell_signals['Close'],
                mode='markers',
                name='Sell',
                marker=dict(color='red', size=10, symbol='triangle-down')
            ),
            row=1, col=1
        )

    # 資産曲線
    equity_df = pd.DataFrame(equity_curve)
    fig.add_trace(
        go.Scatter(
            x=equity_df['date'],
            y=equity_df['value'],
            mode='lines',
            name='Portfolio Value',
            line=dict(color='purple', width=2)
        ),
        row=2, col=1
    )

    # レイアウト設定
    fig.update_layout(
        height=800,
        showlegend=True,
        xaxis_rangeslider_visible=False,
        template='plotly_white'
    )

    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price (JPY)", row=1, col=1)
    fig.update_yaxes(title_text="Portfolio Value (JPY)", row=2, col=1)

    # HTMLに変換
    return fig.to_html(full_html=False, include_plotlyjs='cdn')
