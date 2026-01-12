"""
Claude APIを使用してバックテスト結果を評価するサービス
"""
import os
from anthropic import Anthropic
from typing import Dict
from dotenv import load_dotenv

# 環境変数を読み込み
load_dotenv()


class ClaudeEvaluator:
    """Claude APIを使用した評価クラス"""

    def __init__(self):
        """初期化"""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY が設定されていません")

        self.client = Anthropic(api_key=api_key)
        self.model = os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")

    def evaluate_backtest_results(
        self,
        ticker: str,
        strategy: str,
        metrics: Dict,
        trades_count: int
    ) -> str:
        """
        バックテスト結果をClaudeで評価

        Args:
            ticker: 銘柄コード
            strategy: 使用した戦略
            metrics: バックテスト結果メトリクス
            trades_count: 取引回数

        Returns:
            str: Claudeによる評価テキスト
        """
        # プロンプトを構築
        prompt = self._build_evaluation_prompt(ticker, strategy, metrics, trades_count)

        try:
            # Claude APIを呼び出し
            message = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text

        except Exception as e:
            error_message = str(e)

            # レート制限エラーの場合
            if "429" in error_message or "rate_limit" in error_message.lower():
                return self._format_rate_limit_error(error_message)

            # その他のエラー
            return f"""## ❌ 評価生成エラー

評価の生成中にエラーが発生しました。

**エラー詳細:**
```
{error_message[:200]}...
```

しばらく時間をおいてから再度お試しください。"""

    def _format_rate_limit_error(self, error_message: str) -> str:
        """
        レート制限エラーを読みやすくフォーマット

        Args:
            error_message: エラーメッセージ

        Returns:
            str: フォーマット済みエラーメッセージ
        """
        return """## ⏳ API利用制限に達しました

**Claude API のレート制限に達しています**

Claude API には以下の制限があります:
- リクエスト回数: プランによって異なります
- トークン数: プランによって異なります

### 📝 対処方法

1. **時間を置いて再試行**
   - しばらく後に再度お試しください

2. **手動で結果を評価**
   - 統計指標を確認してご自身で判断してください
   - チュートリアルページに評価の見方を掲載しています

3. **APIキーを確認**
   - APIキーとプランの状態を確認してください
   - [Anthropic Console](https://console.anthropic.com/) で確認できます

### 💡 統計指標の簡易評価

結果画面の統計指標から以下を確認できます:

**良い結果の目安:**
- ✅ 総リターンがプラス
- ✅ 勝率が50%以上
- ✅ プロフィットファクターが1.5以上
- ✅ 最大ドローダウンが-20%以内
- ✅ シャープレシオが1.0以上

詳しくは [チュートリアル](/tutorial) の「結果の見方」セクションをご覧ください。

---

*この機能はClaude APIを使用しています。*
"""

    def _build_evaluation_prompt(
        self,
        ticker: str,
        strategy: str,
        metrics: Dict,
        trades_count: int
    ) -> str:
        """
        評価用のプロンプトを構築（最適化版）

        Args:
            ticker: 銘柄コード
            strategy: 使用した戦略
            metrics: バックテスト結果メトリクス
            trades_count: 取引回数

        Returns:
            str: 評価用プロンプト
        """
        # 戦略名を短縮形に変換
        strategy_names = {
            'ma_cross': '移動平均クロス',
            'rsi': 'RSI',
            'combined': '複合(MA+RSI)'
        }
        strategy_ja = strategy_names.get(strategy, strategy)

        # 簡潔なプロンプト
        prompt = f"""株式バックテスト結果を初心者向けに評価してください。

銘柄:{ticker} 戦略:{strategy_ja} 期間:5年

結果:
- リターン:{metrics.get('total_return', 0):.1f}%
- 勝率:{metrics.get('win_rate', 0):.1f}%
- 取引:{trades_count}回
- PF:{metrics.get('profit_factor', 0):.2f}
- DD:{metrics.get('max_drawdown', 0):.1f}%
- SR:{metrics.get('sharpe_ratio', 0):.2f}

以下の形式で簡潔に評価してください:

## 総合評価 ⭐️X/5
[一言評価]

## 強み
1. [ポイント1]
2. [ポイント2]
3. [ポイント3]

## 弱み・注意点
1. [ポイント1]
2. [ポイント2]
3. [ポイント3]

## 実践アドバイス
[初心者向けの具体的なアドバイス]

## 改善案
[具体的な改善提案]

注意:過去の結果は将来の成果を保証するものではありません"""

        return prompt

    def get_strategy_advice(self, strategy: str) -> str:
        """
        特定の戦略についての一般的なアドバイスを取得

        Args:
            strategy: 戦略名

        Returns:
            str: 戦略に関するアドバイス
        """
        strategy_names = {
            'ma_cross': '移動平均クロス戦略',
            'rsi': 'RSI戦略',
            'combined': '複合戦略（MA + RSI）'
        }
        strategy_ja = strategy_names.get(strategy, strategy)

        prompt = f"""{strategy_ja}について、初心者向けに以下の点を300字程度で簡潔に説明してください：

1. この戦略の基本的な考え方
2. どんな相場で有効か
3. 使用する際の注意点

分かりやすく、平易な日本語で説明してください。"""

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            return f"アドバイスの生成中にエラーが発生しました: {str(e)}"
