# Claude Code 30日間学習プロジェクト

このディレクトリには、Claude Codeの機能を30日間で学習するための実践プロジェクトが含まれています。

## 📁 フォルダ構成

```
20251211/
├── README.md                       # このファイル
├── claude-learning-roadmap.md      # 30日間の学習ロードマップ
├── edit-instruction-guide.md       # Editツールの使い方ガイド
│
├── day1/                           # Day 1: セットアップと基本操作
│   ├── hello.py                   # 最初のPythonプログラム（対話型）
│   └── hello_test.py              # テスト版の挨拶プログラム
│
└── day2/                           # Day 2: ファイル操作の基本
    ├── todo_app.py                # ToDoアプリ（Python）
    ├── index.html                 # ToDoアプリのHTML
    ├── style.css                  # ToDoアプリのCSS
    └── day2-summary.md            # Day 2の学習まとめ
```

## 📚 学習の進め方

### Day 1: セットアップと基本操作 ✅
**学んだこと**:
- Claude Codeとの基本的な対話
- Read ツールでファイル読み取り
- Write ツールでファイル作成
- Bash ツールでコマンド実行
- TodoWrite でタスク管理

**成果物**:
- `hello.py` - シンプルな挨拶プログラム
- `hello_test.py` - 自動実行可能版

### Day 2: ファイル操作の基本 ✅
**学んだこと**:
- Edit ツールで既存ファイルを編集
- 複数ファイルの同時編集
- Python + HTML + CSS の連携
- 実践的な機能追加（編集機能）

**成果物**:
- `todo_app.py` - タスク追加・完了・削除・編集機能
- `index.html` - 美しいUI
- `style.css` - レスポンシブデザイン
- `day2-summary.md` - 詳細な学習まとめ

### Day 3: コード検索とナビゲーション（次回）
**予定内容**:
- Grep ツールでコード検索
- Glob ツールでファイル検索
- 正規表現の活用
- 大規模コードベースでのナビゲーション

## 🎯 各Dayの実行方法

### Day 1
```bash
# 対話型プログラム
python day1/hello.py

# テスト版（自動実行）
python day1/hello_test.py
```

### Day 2
```bash
# ToDoアプリを実行
python day2/todo_app.py

# HTMLをブラウザで開く
# day2/index.html をダブルクリック
```

## 📖 参考ドキュメント

### 基本ガイド
- [claude-learning-roadmap.md](claude-learning-roadmap.md) - 30日間の完全ロードマップ
- [edit-instruction-guide.md](edit-instruction-guide.md) - Editツールの正しい使い方

### Day別まとめ
- [day2/day2-summary.md](day2/day2-summary.md) - ファイル操作の詳細ガイド

## 🛠️ 使用しているツール

### ファイル操作
- **Read** - ファイルの読み取り
- **Write** - 新規ファイルの作成
- **Edit** - 既存ファイルの編集
- **Glob** - ファイル名パターン検索
- **Grep** - コンテンツ検索

### 実行とタスク管理
- **Bash** - コマンド実行
- **TodoWrite** - タスクの追跡

### 高度な機能（今後学習予定）
- **Task** - 専門エージェントの起動
- **WebSearch** - Web検索
- **WebFetch** - Webコンテンツ取得

## 💡 学習のヒント

1. **実践重視**: 毎日必ず手を動かす
2. **小さく始める**: 簡単なタスクから徐々に複雑化
3. **自然な指示**: 「〇〇を追加して」など自然な言葉でOK
4. **失敗を恐れない**: エラーから学ぶことが重要

## 🔗 次のステップ

- [ ] Day 3: コード検索とナビゲーション
- [ ] Day 4: Bash/ターミナル操作
- [ ] Day 5: Git操作の基礎
- [ ] Day 6: タスク管理（Todo機能）
- [ ] Day 7: Week 1の復習

## 📝 メモ

- このプロジェクトは2025年12月11日に開始
- 1日30分の学習を目安に進める
- わからないことはClaude Codeに質問する
- 各Dayの成果物は対応するフォルダに整理

---

**Let's master Claude Code together! 🚀**
