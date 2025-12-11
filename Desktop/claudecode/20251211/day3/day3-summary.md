# Day 3 まとめ: コード検索とナビゲーション

## 学んだツール

### 1. Grep ツール（コンテンツ検索）★最重要★

**用途**: ファイルの内容から特定のパターンを検索する

**基本パラメータ**:
```
- pattern: 検索パターン（文字列または正規表現）
- path: 検索するディレクトリ（省略可）
- output_mode: 出力モード
  - "files_with_matches" - ファイル名のみ表示（デフォルト）
  - "content" - マッチした行を表示
  - "count" - マッチ数をカウント
- -n: 行番号を表示（contentモードのみ）
- -i: 大文字小文字を区別しない
- -C: 前後N行を表示（コンテキスト）
- type: ファイルタイプで絞り込み（py, js, など）
```

**実践例**:

#### 例1: 基本的な検索
```
pattern: "email"
path: "day3"
output_mode: "files_with_matches"

結果: emailを含むファイル名のリスト
```

#### 例2: 内容と行番号を表示
```
pattern: "email"
path: "day3"
output_mode: "content"
-n: true

結果:
user.py:11:    def __init__(self, user_id, name, email):
user.py:14:        self.email = email
...
```

#### 例3: 正規表現で関数定義を検索
```
pattern: "^def "
path: "day3"
output_mode: "content"

結果: すべての関数定義
```

#### 例4: コンテキスト付きで検索
```
pattern: "raise ValueError"
output_mode: "content"
-C: 2

結果: エラー処理の前後2行も表示
```

---

### 2. Glob ツール（ファイル名検索）

**用途**: ファイル名のパターンマッチング

**パターン構文**:
```
*        - 任意の文字列
?        - 任意の1文字
**       - 再帰的にすべてのディレクトリ
[abc]    - a, b, c のいずれか
{py,js}  - py または js
```

**実践例**:

#### 例1: すべてのPythonファイル
```
pattern: "**/*.py"

結果: プロジェクト全体の.pyファイル
```

#### 例2: 特定ディレクトリのみ
```
pattern: "*.py"
path: "day3"

結果: day3ディレクトリの.pyファイルのみ
```

#### 例3: 複数の拡張子
```
pattern: "**/*.{html,css}"

結果: すべての.htmlと.cssファイル
```

#### 例4: 特定の名前パターン
```
pattern: "**/test_*.py"

結果: test_で始まるPythonファイル
```

---

## 検索のベストプラクティス

### ✅ DO（やるべきこと）

1. **まずファイル名で絞り込む（Glob）**
   ```
   ステップ1: Glob で対象ファイルを特定
   ステップ2: Grep で内容を検索
   ```

2. **適切な output_mode を選ぶ**
   ```
   - ファイル特定: files_with_matches
   - 詳細確認: content + -n
   - 統計情報: count
   ```

3. **正規表現を活用**
   ```
   ^      - 行頭
   $      - 行末
   \w+    - 単語
   .*     - 任意の文字列
   [0-9]+ - 数字
   ```

4. **コンテキストを含めて表示**
   ```
   -C 2  - 前後2行
   -A 3  - 後3行
   -B 1  - 前1行
   ```

### ❌ DON'T（避けるべきこと）

1. **あいまいすぎる検索**
   ```
   ❌ pattern: "a"  → 結果が多すぎる
   ✅ pattern: "^class.*:"  → クラス定義のみ
   ```

2. **type指定を忘れる**
   ```
   ❌ すべてのファイルから検索（遅い）
   ✅ type: "py" で絞り込む
   ```

3. **検索結果を読まずに編集**
   ```
   ❌ Grep → すぐEdit
   ✅ Grep → Read → Edit
   ```

---

## 実践的な検索パターン集

### Python開発

```python
# クラス定義を検索
pattern: "^class \w+:"

# 関数定義を検索
pattern: "^def \w+"

# importを検索
pattern: "^import |^from .* import"

# TODOコメントを検索
pattern: "# TODO"

# エラー処理を検索
pattern: "raise \w+Error"

# docstringを検索
pattern: '""".*"""'
```

### JavaScript/TypeScript

```javascript
# 関数定義を検索
pattern: "function \w+|const \w+ = "

# クラス定義
pattern: "^class \w+"

# console.log を検索（デバッグ用）
pattern: "console\.log"

# exportを検索
pattern: "^export "
```

### HTML/CSS

```css
# CSSクラス定義
pattern: "\.\w+ \{"

# IDセレクタ
pattern: "#\w+ \{"

# HTMLタグ
pattern: "<\w+.*>"
```

---

## 検索ワークフロー

### パターン1: 機能を探す

```
1. Glob で関連ファイルを特定
   pattern: "**/*user*.py"

2. Grep で関数/クラスを探す
   pattern: "^def |^class "

3. Read で詳細を確認
   file_path: 見つかったファイル
```

### パターン2: バグを修正

```
1. Grep でエラーメッセージを検索
   pattern: "エラーメッセージの一部"

2. Grep でそのコードの使用箇所を検索
   pattern: "問題の関数名"

3. Read → Edit で修正
```

### パターン3: リファクタリング

```
1. Grep で対象コードを検索
   pattern: "古い関数名"
   output_mode: "files_with_matches"

2. 各ファイルを Read

3. Edit で一つずつ変更

4. Grep で変更確認
   pattern: "新しい関数名"
```

### パターン4: コードレビュー

```
1. Grep でコード品質チェック
   pattern: "# TODO|# FIXME|# HACK"

2. Grep でセキュリティチェック
   pattern: "password|secret|api_key"

3. Grep でベストプラクティスチェック
   pattern: "print\(|console\.log"
```

---

## 実践演習で学んだこと

### 今日作成したファイル

1. **user.py** - ユーザー管理
   - User クラス
   - create_user, find_user_by_email 関数

2. **product.py** - 商品管理
   - Product クラス
   - create_product, find_product_by_name 関数

3. **order.py** - 注文管理
   - Order クラス
   - create_order, find_orders_by_user 関数

### 検索で実現したこと

✅ すべてのクラス定義を一瞬で検索
✅ すべてのエラー処理を確認
✅ 特定のメソッド（get_info）を検索
✅ 検索結果を元に3ファイルを同時編集

---

## 高度なテクニック

### 1. 複数パターンの組み合わせ

```bash
# クラス定義とその行番号
Grep: pattern: "^class \w+:" output_mode: "content" -n: true

# そのクラスのメソッド
Grep: pattern: "    def " path: "特定ファイル"
```

### 2. 除外検索

```bash
# "test" を含まないファイルから検索
Glob: pattern: "**/!(*test*).py"
```

### 3. 大文字小文字を区別しない

```bash
Grep: pattern: "user" -i: true
# → USER, User, user すべてにマッチ
```

### 4. マッチ数のカウント

```bash
Grep: pattern: "def " output_mode: "count"
# → 各ファイルの関数数を表示
```

---

## トラブルシューティング

### 問題: 検索結果が多すぎる

**解決策**:
1. Glob で先にファイルを絞る
2. type パラメータを使う
3. 正規表現をより具体的にする

### 問題: 期待した結果が見つからない

**解決策**:
1. -i オプションで大文字小文字を無視
2. パターンをより広く（"email" → "mail"）
3. 正規表現の特殊文字をエスケープ

### 問題: 正規表現が動かない

**解決策**:
1. 特殊文字をエスケープ（\., \(, \) など）
2. シンプルな文字列検索から始める
3. オンライン正規表現テスターで確認

---

## Day 3 で学んだ具体的スキル

### Grep マスター
- ✅ 基本的なテキスト検索
- ✅ 正規表現検索
- ✅ output_mode の使い分け
- ✅ コンテキスト表示（-C, -A, -B）
- ✅ ファイルタイプ指定

### Glob マスター
- ✅ ワイルドカード（*, **, ?）
- ✅ 再帰的検索
- ✅ 複数拡張子の指定
- ✅ ディレクトリ指定

### 実践スキル
- ✅ 検索 → 確認 → 編集のワークフロー
- ✅ 複数ファイルの一括編集
- ✅ コードベースのナビゲーション

---

## 次のステップ: Day 4 予習

**Day 4: Bash/ターミナル操作** では:

- Bash ツールの高度な使い方
- パッケージ管理（npm, pip）
- ビルドとテストの自動化
- バックグラウンド実行

を学びます！

---

## 復習クイズ

1. ファイル名で検索するツールは？
   → **Glob**

2. ファイルの中身を検索するツールは？
   → **Grep**

3. Grepで行番号を表示するには？
   → **-n: true + output_mode: "content"**

4. すべてのサブディレクトリを検索するパターンは？
   → ** **/ **

5. 検索結果を元に編集する前に必ずすべきことは？
   → **Read で内容を確認**

6. 正規表現で「行頭」を表すのは？
   → **^**

7. 前後の行も表示するオプションは？
   → **-C: N**

---

## 便利な検索チートシート

### よく使うGrepパターン

```
^def          - 関数定義
^class        - クラス定義
TODO|FIXME    - TODOコメント
import.*from  - import文
raise \w+     - エラー送出
\w+@\w+       - メールアドレス
```

### よく使うGlobパターン

```
**/*.py       - すべての.pyファイル
**/test_*.py  - テストファイル
**/*.{js,ts}  - JavaScriptとTypeScript
day*/         - dayで始まるディレクトリ
```

---

**おめでとうございます！Day 3 完了です！** 🎉

検索とナビゲーションのスキルを完全にマスターしました。
これで大規模なコードベースでも効率的に作業できます！
