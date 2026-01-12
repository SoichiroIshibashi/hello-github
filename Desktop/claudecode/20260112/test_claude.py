"""
Claude API連携テストプログラム
"""
import os
import sys
from dotenv import load_dotenv
from anthropic import Anthropic

# Windows console encoding fix
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# 環境変数を読み込み
load_dotenv()

def test_claude_connection():
    """Claude APIへの接続をテスト"""
    print("=" * 60)
    print("Claude API 連携テスト")
    print("=" * 60)

    # APIキーの確認
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ エラー: ANTHROPIC_API_KEY が設定されていません")
        print("   .env ファイルを確認してください")
        return False

    print(f"✅ APIキー: {api_key[:10]}...{api_key[-4:]}")

    # モデル名の確認
    model_name = os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")
    print(f"✅ モデル: {model_name}")

    # API初期化
    try:
        client = Anthropic(api_key=api_key)
        print("✅ API設定完了")
    except Exception as e:
        print(f"❌ API設定エラー: {e}")
        return False

    # 簡単なテストプロンプト
    print("\n" + "-" * 60)
    print("テストプロンプトを送信中...")
    print("-" * 60)

    test_prompt = """こんにちは。これはテストです。
以下の形式で簡潔に応答してください:

## 接続状態
正常

## 応答内容
テスト成功

一言コメントを追加してください。"""

    try:
        message = client.messages.create(
            model=model_name,
            max_tokens=1000,
            messages=[
                {"role": "user", "content": test_prompt}
            ]
        )
        print("\n✅ レスポンス受信成功!\n")
        print("=" * 60)
        print("Claude からの応答:")
        print("=" * 60)
        print(message.content[0].text)
        print("=" * 60)
        return True

    except Exception as e:
        print(f"\n❌ リクエストエラー: {str(e)[:200]}")

        # エラーの種類を判定
        error_str = str(e)
        if "429" in error_str or "rate_limit" in error_str.lower():
            print("\n⚠️ レート制限エラー:")
            print("   - APIのレート制限に達しています")
            print("   - しばらく時間をおいてから再試行してください")

        return False

def test_optimized_prompt():
    """最適化されたプロンプトをテスト"""
    print("\n" + "=" * 60)
    print("最適化プロンプトのトークン数推定")
    print("=" * 60)

    # サンプルメトリクス
    metrics = {
        'total_return': 25.5,
        'win_rate': 65.0,
        'profit_factor': 2.1,
        'max_drawdown': -12.3,
        'sharpe_ratio': 1.5
    }

    # 最適化されたプロンプト
    prompt = f"""株式バックテスト結果を初心者向けに評価してください。

銘柄:7203.T 戦略:移動平均クロス 期間:5年

結果:
- リターン:{metrics['total_return']:.1f}%
- 勝率:{metrics['win_rate']:.1f}%
- 取引:15回
- PF:{metrics['profit_factor']:.2f}
- DD:{metrics['max_drawdown']:.1f}%
- SR:{metrics['sharpe_ratio']:.2f}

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

    # 文字数とトークン数の推定
    char_count = len(prompt)
    # 日本語は約1.5文字で1トークン（概算）
    estimated_tokens = char_count // 1.5

    print(f"文字数: {char_count}文字")
    print(f"推定トークン数: {int(estimated_tokens)}トークン")
    print(f"\n✅ 目標: 250-300トークン")

    if estimated_tokens <= 300:
        print(f"✅ 最適化成功! ({int(estimated_tokens)}トークン ≤ 300)")
    else:
        print(f"⚠️ さらに最適化が必要 ({int(estimated_tokens)}トークン > 300)")

    print("\nプロンプトプレビュー:")
    print("-" * 60)
    print(prompt)
    print("-" * 60)

def main():
    """メイン処理"""
    print("\n" + "=" * 60)
    print()

    # 接続テスト
    success = test_claude_connection()

    # プロンプトテスト
    test_optimized_prompt()

    print("\n" + "=" * 60)
    if success:
        print("✅ すべてのテスト完了! Claude API連携は正常です")
    else:
        print("⚠️ テスト失敗。上記のエラーを確認してください")
    print("=" * 60)
    print()

if __name__ == "__main__":
    main()
