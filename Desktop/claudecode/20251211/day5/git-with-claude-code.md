# Claude CodeとGitの最強コンビネーション

## 🎯 Claude Codeでコーディングする時のGit活用法

---

## 💡 基本戦略: 「こまめにコミット」

### なぜこまめにコミット？

Claude Codeと作業していると：
- ✅ 短時間でたくさんコードが生成される
- ✅ 複数のファイルを同時に編集する
- ✅ 試行錯誤を繰り返す

だから、**セーブポイント**をこまめに作るのが重要！

---

## 🎮 実践パターン

### パターン1: 機能ごとにコミット

**シチュエーション**: ToDoアプリを作っている

```bash
# ステップ1: 基本構造を作る
「ToDoアプリの基本構造を作って」
→ ファイル作成完了
→ git add . && git commit -m "Add basic todo app structure"

# ステップ2: 削除機能を追加
「タスク削除機能を追加して」
→ 機能追加完了
→ git add . && git commit -m "Add delete task feature"

# ステップ3: 編集機能を追加
「タスク編集機能を追加して」
→ 機能追加完了
→ git add . && git commit -m "Add edit task feature"
```

**メリット**:
- 🎯 各機能が独立したコミットになる
- ↩️ 特定の機能だけ戻せる
- 📖 履歴が読みやすい

---

### パターン2: Claude Codeに依頼する前後でコミット

**Before（依頼前）**:
```bash
git add .
git commit -m "Save current state before adding new feature"
```

**After（依頼後）**:
```bash
# Claude Codeが変更完了
git add .
git commit -m "Add search feature (implemented by Claude Code)"
```

**メリット**:
- 😌 失敗しても安心
- 🔄 気に入らなければ前の状態に戻せる
- 🤖 Claude Codeの変更を明確に記録

---

### パターン3: 実験的な変更は別ブランチで

**シチュエーション**: 大胆なリファクタリングを試したい

```bash
# 実験用ブランチを作成
git branch experiment
git checkout experiment

# Claude Codeに依頼
「全体をクラスベースに書き換えて」
→ 大規模な変更

# 結果を確認
テストして、良ければ...
git checkout master
git merge experiment

# ダメなら...
git checkout master
git branch -d experiment  # 実験を捨てる
```

**メリット**:
- 🛡️ 元のコードは絶対に壊れない
- 🧪 自由に実験できる
- ✨ 良ければ統合、ダメなら破棄

---

## 📝 Claude Codeとの作業フロー（推奨）

### フロー1: 新機能開発

```
1. 現在の状態をコミット
   git commit -m "Save before new feature"

2. Claude Codeに依頼
   「〇〇機能を追加して」

3. テストする
   python test.py

4. OKならコミット
   git commit -m "Add 〇〇 feature"

5. NGなら戻す
   git checkout .
```

---

### フロー2: バグ修正

```
1. バグを発見
   「あれ？このバグいつから？」

2. 履歴を確認
   git log --oneline
   git show <コミットID>

3. Claude Codeに依頼
   「〇〇のバグを修正して」

4. 修正確認してコミット
   git commit -m "Fix 〇〇 bug"
```

---

### フロー3: 大規模リファクタリング

```
1. 実験用ブランチ作成
   git checkout -b refactor

2. Claude Codeに依頼
   「コードを整理して」

3. 動作確認
   すべてのテストが通るか確認

4. 良ければマージ
   git checkout master
   git merge refactor

5. ダメなら破棄
   git checkout master
   git branch -d refactor
```

---

## 🎬 実際の例（Day 1-5）

### あなたが今日やったこと

```bash
# 最初のコミット
git commit -m "Add Day 1-4 learning materials"
→ 22ファイル、2979行を記録

# 2回目のコミット
git commit -m "Add update history to calculator.py"
→ 3行追加を記録
```

**これがあるおかげで**:
- ✅ Day 1の状態に戻れる
- ✅ Day 4だけの変更を見れる
- ✅ どのファイルをいつ作ったか分かる

---

## 🔥 実践的なコマンド集

### 作業開始時

```bash
# 今日の作業を始める前
git status  # 現在の状態確認
git log --oneline -5  # 最近の履歴確認
```

---

### Claude Codeに依頼中

```bash
# 依頼前にセーブポイント
git add .
git commit -m "Save before Claude Code changes"

# Claude Codeが作業中...

# 変更を確認
git diff  # 何が変わったか確認
git status  # どのファイルが変更されたか
```

---

### 作業完了時

```bash
# 良い変更ならコミット
git add .
git commit -m "Add new feature with Claude Code"

# 気に入らない変更なら戻す
git checkout .  # すべて元に戻す
git checkout <ファイル名>  # 特定ファイルだけ戻す
```

---

## 💎 上級テクニック

### テクニック1: コミットメッセージに詳細を

```bash
git commit -m "$(cat <<'EOF'
Add user authentication feature

- Created User class with login/logout methods
- Added password hashing with bcrypt
- Implemented session management
- Added unit tests for auth flow

Generated with Claude Code
EOF
)"
```

**メリット**: 後で見返した時に何をしたか明確！

---

### テクニック2: 段階的なコミット

```bash
# Claude Codeが5個のファイルを変更した
# でも、関連する変更ごとにコミットしたい

git add user.py auth.py
git commit -m "Add user authentication"

git add test_user.py test_auth.py
git commit -m "Add tests for authentication"

git add README.md
git commit -m "Update documentation"
```

**メリット**: 履歴がきれい！機能ごとに戻せる！

---

### テクニック3: 作業の一時保存

```bash
# 作業途中だけど、別のことをしたい
git stash  # 今の変更を一時保存

# 別の作業...

git stash pop  # 保存した変更を戻す
```

---

## 🎯 実践演習: 今やってみよう！

### ミッション: Day 5のまとめをコミットしよう

```bash
# 1. 現在の状態確認
git status

# 2. Day 5のファイルを追加
git add day5/

# 3. コミット
git commit -m "Complete Day 5: Git basics and benefits explanation"

# 4. 履歴確認
git log --oneline
```

---

## 📚 まとめ: Claude Code × Git = 最強

### Claude Codeの強み
- 🤖 高速なコード生成
- 💡 複数ファイルの同時編集
- 🔧 リファクタリング

### Gitの強み
- 💾 変更履歴の記録
- ↩️ いつでも元に戻せる
- 🌿 安全な実験環境

### 組み合わせると...
- ✨ **高速開発 + 完全な安全性**
- 🚀 **大胆な変更 + 失敗を恐れない**
- 📖 **明確な履歴 + 振り返りやすい**

---

## 🎓 次のステップ

1. **今日から実践**
   - Claude Codeに依頼する前後でコミット
   - 機能追加ごとにコミット

2. **慣れてきたら**
   - ブランチを使った実験
   - 詳細なコミットメッセージ

3. **さらに上達したら**
   - GitHubにpush（バックアップ）
   - Pull Requestでコードレビュー

---

**Git × Claude Code で、快適な開発ライフを！** 🚀
