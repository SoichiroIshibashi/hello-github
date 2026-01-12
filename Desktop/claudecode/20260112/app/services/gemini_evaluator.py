"""
Gemini APIを使用してバックテスト結果を評価するサービス
"""
import os
import google.generativeai as genai
from typing import Dict, Optional
from dotenv import load_dotenv

# 環境変数を読み込み
load_dotenv()


class GeminiEvaluator:
    """Gemini APIを使用した評価クラス"""

    def __init__(self):
        """初期化"""
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY が設定されていません")

        genai.configure(api_key=api_key)
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.model = genai.GenerativeModel(self.model_name)

    def evaluate_backtest_results(
        self,
        ticker: str,
        strategy: str,
        metrics: Dict,
        trades_count: int
    ) -> str:
        """
        バックテスト結果をGeminiで評価

        Args:
            ticker: 銘柄コード
            strategy: 使用した戦略
            metrics: バックテスト結果メトリクス
            trades_count: 取引回数

        Returns:
            str: Geminiによる評価テキスト
        """
        # プロンプトを構築
        prompt = self._build_evaluation_prompt(ticker, strategy, metrics, trades_count)

        try:
            # Gemini APIを呼び出し
            response = self.model.generate_content(prompt)
            return response.text

        except Exception as e:
            error_message = str(e)

            # クォータ超過エラーの場合
            if "429" in error_message or "quota" in error_message.lower():
                return self._format_quota_error(error_message)

            # その他のエラー
            return f"## ❌ 評価生成エラー\n\n評価の生成中にエラーが発生しました。\n\n**エラー詳細:**\n```\n{error_message[:200]}...\n```\n\nしばらく時間をおいてから再度お試しください。"

    def _format_quota_error(self, error_message: str) -> str:
        """
        クォータ超過エラーを読みやすくフォーマット

        Args:
            error_message: エラーメッセージ

        Returns:
            str: フォーマット済みエラーメッセージ
        """
        # リトライ時間を抽出
        retry_time = "しばらく"
        if "retry in" in error_message.lower():
            try:
                import re
                match = re.search(r'retry in (\d+)', error_message)
                if match:
                    seconds = int(match.group(1))
                    if seconds < 60:
                        retry_time = f"約{seconds}秒"
                    else:
                        minutes = seconds // 60
                        retry_time = f"約{minutes}分"
            except:
                pass

        return f"""## ⏳ API利用制限に達しました

**Gemini API の無料枠制限に達しています**

Google Gemini API の無料プランには以下の制限があります:
- リクエスト回数: 1分あたり15回、1日あたり1,500回
- トークン数: 1分あたり100万トークン、1日あたり150万トークン

### 📝 対処方法

1. **時間を置いて再試行**
   - {retry_time}後に再度お試しください

2. **手動で結果を評価**
   - 統計指標を確認してご自身で判断してください
   - チュートリアルページに評価の見方を掲載しています

3. **APIキーを確認**
   - 新しいAPIキーを取得することも可能です
   - [Google AI Studio](https://aistudio.google.com/app/apikey) で取得できます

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

*この機能は無料のGemini APIを使用しているため、利用制限があります。ご理解ください。*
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

        # 簡潔なプロンプト（約250-300トークン）
        prompt = f"""株式バックテスト結果を初心者向けに評価。

銘柄:{ticker} 戦略:{strategy_ja} 期間:5年

結果:
- リターン:{metrics.get('total_return', 0):.1f}%
- 勝率:{metrics.get('win_rate', 0):.1f}%
- 取引:{trades_count}回
- PF:{metrics.get('profit_factor', 0):.2f}
- DD:{metrics.get('max_drawdown', 0):.1f}%
- SR:{metrics.get('sharpe_ratio', 0):.2f}

以下の形式で簡潔に評価:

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
[初心者向け]

## 改善案
[具体的提案]

注意:過去結果≠未来保証"""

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

        prompt = f"""
{strategy_ja}について、初心者向けに以下の点を300字程度で簡潔に説明してください：

1. この戦略の基本的な考え方
2. どんな相場で有効か
3. 使用する際の注意点

絵文字を使って分かりやすく、平易な日本語で説明してください。
"""

        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"アドバイスの生成中にエラーが発生しました: {str(e)}"
