# Day 4 まとめ: Bash/ターミナル操作

## 学んだツール

### 1. Bash ツール（コマンド実行）★最重要★

**用途**: コマンドラインでプログラムやスクリプトを実行する

**基本パラメータ**:
```
- command: 実行するコマンド（必須）
- description: コマンドの説明（推奨）
- timeout: タイムアウト（ミリ秒、デフォルト120000）
- run_in_background: バックグラウンド実行（true/false）
```

**実践例**:

#### 例1: 基本的なコマンド実行
```bash
command: "python calculator.py"
description: "Run calculator program"

結果: プログラムが実行される
```

#### 例2: コマンドライン引数付き
```bash
command: "python calculator.py 10 + 5"
description: "Calculate 10 + 5"

結果: 15
```

#### 例3: 複数コマンドの連鎖
```bash
command: "cd day4 && python test_calculator.py"
description: "Change directory and run tests"

重要: && で成功時のみ次を実行
     ; で結果に関わらず次を実行
```

#### 例4: パイプとリダイレクト
```bash
command: "python long_task.py > output.txt 2>&1"
description: "Run task and save output"

> で標準出力をファイルへ
2>&1 でエラー出力も同じファイルへ
```

---

## Bashツールの活用シーン

### 🐍 Python開発

#### プログラム実行
```bash
python script.py
python -m module_name
python -c "print('Hello')"
```

#### パッケージ管理
```bash
# インストール
pip install package_name
pip install -r requirements.txt

# アップグレード
pip install --upgrade package_name

# リスト表示
pip list
pip show package_name

# アンインストール
pip uninstall package_name
```

#### テスト実行
```bash
# unittest
python -m unittest test_file.py
python -m unittest test_file.py -v  # 詳細表示
python -m unittest test_file.py -q  # 静かに実行

# pytest（インストール必要）
pytest
pytest -v
pytest test_specific.py
```

---

### 📦 プロジェクト管理

#### ディレクトリ操作
```bash
mkdir new_folder
cd folder_name
ls -la
pwd
rm -rf folder_name  # 注意: 削除は取り消せない
```

#### ファイル操作
```bash
cp source.py dest.py
mv old.py new.py
cat file.py
head -n 10 file.py  # 最初の10行
tail -n 10 file.py  # 最後の10行
```

#### 環境確認
```bash
python --version
pip --version
which python
echo $PATH
```

---

## 実践プロジェクト

### 今日作成したファイル

1. **calculator.py** - 電卓アプリケーション
   - 基本的な計算機能
   - コマンドライン引数対応
   - エラーハンドリング

2. **test_calculator.py** - ユニットテスト
   - 6つのテストケース
   - unittestフレームワーク使用
   - 全テスト合格

3. **requirements.txt** - 依存パッケージ
   - colorama (カラー出力)
   - requests (HTTP通信)

4. **colorful_stats.py** - 統計表示
   - coloramaを使用
   - プロジェクト統計
   - カラフルな出力

5. **build.sh** - ビルドスクリプト
   - テスト実行
   - コード検証
   - ビルドパイプライン

6. **long_task.py** - 長時間タスク
   - バックグラウンド実行のデモ
   - 進捗表示

---

## ベストプラクティス

### ✅ DO（やるべきこと）

1. **descriptionを必ず書く**
   ```python
   ✅ description: "Run unit tests"
   ❌ description省略
   ```

2. **エラーハンドリング**
   ```bash
   # コマンドの成功を確認
   python script.py && echo "Success!"

   # 失敗時の処理
   python script.py || echo "Failed!"
   ```

3. **タイムアウトを設定**
   ```python
   # 長時間かかる処理
   timeout: 300000  # 5分
   ```

4. **出力をクリーンに**
   ```bash
   # 不要な出力を抑制
   pip install -q package_name
   python script.py > /dev/null 2>&1
   ```

### ❌ DON'T（避けるべきこと）

1. **危険なコマンドを不用意に実行**
   ```bash
   ❌ rm -rf /  # システム破壊
   ❌ sudo ...  # 権限昇格は慎重に
   ```

2. **パスワードやシークレットをコマンドに含める**
   ```bash
   ❌ curl -u user:password http://...
   ✅ 環境変数を使用
   ```

3. **長時間タスクをforegroundで実行**
   ```bash
   ❌ 10分かかるビルドをforeground実行
   ✅ run_in_background: true を使用
   ```

---

## コマンドチェーンのパターン

### パターン1: 成功時のみ次へ（&&）
```bash
cd project && npm install && npm test
# cdが成功 → installが成功 → testを実行
```

### パターン2: 失敗時の処理（||）
```bash
python script.py || echo "Script failed!"
# scriptが失敗したらメッセージ表示
```

### パターン3: 常に次へ（;）
```bash
echo "Starting..."; python script.py; echo "Done!"
# 結果に関わらず全て実行
```

### パターン4: パイプ（|）
```bash
cat file.txt | grep "pattern" | wc -l
# ファイル → 検索 → 行数カウント
```

---

## 実践的なビルドパイプライン

### 基本的なビルド
```bash
#!/bin/bash
echo "[1/3] Installing dependencies..."
pip install -r requirements.txt

echo "[2/3] Running tests..."
python -m unittest discover -s tests

echo "[3/3] Building..."
python setup.py build

echo "[SUCCESS] Build complete!"
```

### 高度なビルド（エラーチェック付き）
```bash
#!/bin/bash

# エラー時に停止
set -e

echo "[1/4] Linting..."
flake8 src/

echo "[2/4] Type checking..."
mypy src/

echo "[3/4] Testing..."
pytest tests/ --cov=src

echo "[4/4] Building..."
python -m build

echo "[SUCCESS] All checks passed!"
```

---

## バックグラウンド実行

### 使用するタイミング
- 長時間かかる処理（ビルド、テスト）
- 並行して他の作業をしたい時
- 複数のプロセスを同時実行

### 使い方
```python
# Bashツールで
run_in_background: true

# 結果を確認
BashOutput(bash_id: "実行ID")
```

### 注意点
- バックグラウンドタスクは完了を待たない
- 必要に応じてBashOutputで確認
- 長時間タスクには適切なtimeoutを設定

---

## トラブルシューティング

### 問題: コマンドが見つからない

**原因**: パスが通っていない
```bash
解決策:
1. which コマンド名  # パスを確認
2. フルパスで実行
3. 環境変数PATHを確認
```

### 問題: 権限エラー

**原因**: 実行権限がない
```bash
解決策:
chmod +x script.sh  # 実行権限を付与
```

### 問題: タイムアウト

**原因**: 処理に時間がかかりすぎる
```python
解決策:
timeout: 600000  # タイムアウトを延長（10分）
```

### 問題: 文字化け

**原因**: Windowsのコンソールエンコーディング
```bash
解決策:
1. VS Codeのターミナルを使用
2. coloramaを使用（init(autoreset=True)）
3. 出力を英語のみにする
```

---

## Day 4 で学んだ具体的スキル

### Bashツール マスター
- ✅ 基本的なコマンド実行
- ✅ コマンドライン引数の使用
- ✅ 複数コマンドの連鎖（&&, ||, ;）
- ✅ パイプとリダイレクト
- ✅ エラーハンドリング

### パッケージ管理 マスター
- ✅ pip install での依存関係インストール
- ✅ requirements.txt の作成と使用
- ✅ パッケージの確認と管理

### テスト・ビルド マスター
- ✅ ユニットテストの作成
- ✅ テストの実行（unittest）
- ✅ ビルドスクリプトの作成
- ✅ パイプラインの構築

### バックグラウンド実行 マスター
- ✅ 長時間タスクの実行
- ✅ run_in_background の使用
- ✅ 進捗の確認

---

## 実践演習の成果

### 実際に実行したコマンド

1. **環境確認**
   ```bash
   python --version  → Python 3.13.2
   which python
   pwd
   ```

2. **プログラム実行**
   ```bash
   python calculator.py
   python calculator.py 15 + 25  → 40.0
   ```

3. **パッケージ管理**
   ```bash
   pip install -q colorama requests
   pip list | grep colorama
   ```

4. **テスト実行**
   ```bash
   python -m unittest test_calculator.py -v
   → 6 tests passed ✓
   ```

5. **統計表示**
   ```bash
   python colorful_stats.py
   → 8 Python files in project
   ```

6. **ビルドスクリプト**
   ```bash
   bash build.sh
   → All checks passed! ✓
   ```

7. **長時間タスク**
   ```bash
   python long_task.py
   → 5秒で完了、結果: 385
   ```

---

## 次のステップ: Day 5 予習

**Day 5: Git操作の基礎** では:

- git status, git diff の使い方
- 変更のステージングとコミット
- コミットメッセージのベストプラクティス
- Claude Codeによる自動コミット機能

を学びます！

---

## 復習クイズ

1. コマンドを実行するツールは？
   → **Bash**

2. 複数コマンドを成功時のみ連鎖するには？
   → **&&**

3. パッケージをインストールするコマンドは？
   → **pip install package_name**

4. ユニットテストを実行するには？
   → **python -m unittest test_file.py**

5. 長時間タスクをバックグラウンドで実行するには？
   → **run_in_background: true**

6. 標準出力をファイルに保存するには？
   → **> filename**

7. requirements.txtからインストールするには？
   → **pip install -r requirements.txt**

---

## 便利なコマンドチートシート

### Python関連
```bash
# 実行
python script.py
python -m module_name

# テスト
python -m unittest discover
python -m unittest test_file.py -v

# パッケージ
pip install package
pip list
pip show package
pip freeze > requirements.txt
```

### ファイル操作
```bash
# 確認
ls -la
pwd
cat file.txt
head -n 10 file.txt
tail -n 10 file.txt

# 操作
mkdir folder
cp source dest
mv old new
rm file
```

### 検索・フィルタ
```bash
# 検索
find . -name "*.py"
grep "pattern" file.txt

# カウント
wc -l file.txt
ls | wc -l
```

### プロセス管理
```bash
# 確認
ps aux | grep python
top

# 停止
Ctrl+C  # 現在のプロセスを停止
kill PID
```

---

## 実践的なコマンド例

### プロジェクトセットアップ
```bash
# 新規プロジェクト
mkdir my_project
cd my_project
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

### 開発ワークフロー
```bash
# コード変更後
python -m unittest discover  # テスト
flake8 .                     # リント
python main.py               # 実行
```

### デバッグ
```bash
# 詳細なエラー出力
python -v script.py

# トレースバック
python -m pdb script.py

# ログを確認
python script.py 2>&1 | tee log.txt
```

---

**おめでとうございます！Day 4 完了です！** 🎉

Bash/ターミナル操作を完全にマスターしました。
コマンドライン、パッケージ管理、テスト、ビルドプロセスを
自由に扱えるようになりました！
