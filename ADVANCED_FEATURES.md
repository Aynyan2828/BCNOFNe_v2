# 高度な機�E - 技術仕様書

---

## 概要E

こ�Eドキュメントでは、完�E自律型AIシスチE��に追加された高度な機�EにつぁE��説明します、E

---

## 1. ベクトルチE�Eタベ�Eス�E�EhromaDB / FAISS�E�E

### 1.1 概要E

AIエージェント�E長期記�Eを強化するため、�EクトルチE�Eタベ�Eスを導�Eしました。テキストを埋め込みベクトルに変換し、意味皁E��類似検索を可能にします、E

### 1.2 サポ�Eトするデータベ�Eス

| チE�Eタベ�Eス | 特徴 | 用送E|
| :--- | :--- | :--- |
| **ChromaDB** | 永続化、メタチE�Eタフィルタ | 汎用皁E��長期記�E |
| **FAISS** | 高速検索、大規模チE�Eタ | 大量�Eドキュメント検索 |

### 1.3 主な機�E

#### 埋め込み生�E

OpenAIの`text-embedding-3-small`モチE��を使用して、テキストを1536次允E�Eベクトルに変換します、E

```python
from vector_db import VectorDatabase

db = VectorDatabase(db_type="chromadb", api_key="YOUR_API_KEY")
embedding = db.generate_embedding("Raspberry PiにつぁE��")
```

#### ドキュメント追加

```python
db.add(
    text="Raspberry Piは小型のシングルボ�Eドコンピュータです、E,
    metadata={"category": "hardware", "source": "manual"}
)
```

#### 類似検索

```python
results = db.search("コンピュータにつぁE��教えて", n_results=5)
for r in results:
    print(f"{r['text']} (距離: {r['distance']:.4f})")
```

### 1.4 ファイル構�E

```
src/
└── vector_db.py          # ベクトルチE�Eタベ�Eス統合モジュール
```

### 1.5 使用侁E

#### ChromaDBを使った長期記�E

```python
from vector_db import VectorDatabase

# 初期匁E
db = VectorDatabase(
    db_type="chromadb",
    db_dir="/home/pi/BCNOFNe_v2/vector_db",
    api_key=os.getenv("OPENAI_API_KEY")
)

# 過去の経験を保孁E
db.add("2024年2朁E1日、ファン制御シスチE��を実裁E��ぁE, {"type": "experience"})
db.add("CPU温度ぁE0°C以上になると警告を送信する", {"type": "knowledge"})

# 関連する記�Eを検索
results = db.search("ファンの制御方法�E?", n_results=3)
```

#### FAISSを使った高速検索

```python
db = VectorDatabase(db_type="faiss", api_key=os.getenv("OPENAI_API_KEY"))

# 大量�Eドキュメントを追加
for doc in documents:
    db.add(doc["text"], metadata=doc["metadata"])

# 高速検索
results = db.search("Raspberry Pi", n_results=10)
```

---

## 2. 自動テスト生成機�E

### 2.1 概要E

Pythonコードから�E動的にユニットテストを生�Eする機�Eです、EPT-4を使用して、包括皁E��チE��トコードを作�Eします、E

### 2.2 主な機�E

#### コード解极E

ASTを使用してPythonコードを解析し、E��数とクラスを抽出します、E

```python
from test_generator import TestGenerator

generator = TestGenerator(api_key="YOUR_API_KEY")
code_info = generator.analyze_code(Path("src/memory.py"))
```

#### チE��ト生戁E

```python
test_path = generator.generate_test_for_file(Path("src/memory.py"))
print(f"チE��トを生�Eしました: {test_path}")
```

#### チE��レクトリ全体�EチE��ト生戁E

```python
test_paths = generator.generate_tests_for_directory(
    Path("src"),
    exclude_patterns=["__init__.py", "test_*.py"]
)
```

#### チE��ト実衁E

```python
result = generator.run_tests()
if result["success"]:
    print("すべてのチE��トが成功しました")
else:
    print(f"チE��トが失敗しました:\n{result['stdout']}")
```

### 2.3 生�Eされるテスト�E特徴

- ✁E**正常系と異常系の両方をテスチE*
- ✁E**エチE��ケースも老E�E**
- ✁E**モチE��を使った外部依存�E刁E��**
- ✁E**docstringで吁E��スト�E目皁E��説昁E*
- ✁E**pytestフレームワークを使用**

### 2.4 ファイル構�E

```
src/
└── test_generator.py     # 自動テスト生成モジュール

tests/
├── test_memory.py        # 自動生成されたチE��チE
├── test_executor.py
└── ...
```

### 2.5 使用侁E

```python
from test_generator import TestGenerator
from pathlib import Path

# 初期匁E
generator = TestGenerator(
    api_key=os.getenv("OPENAI_API_KEY"),
    test_dir="/home/pi/BCNOFNe_v2/tests"
)

# 単一ファイルのチE��ト生戁E
test_path = generator.generate_test_for_file(Path("src/memory.py"))

# チE��ト実衁E
result = generator.run_tests()
print(result["stdout"])
```

---

## 3. 高度な自己進化機�E

### 3.1 概要E

従来の自己進化機�Eを大幁E��強化し、以下�E機�Eを追加しました、E

- ✁E**褁E��ファイルにまたがる修正**
- ✁E**Git連携�E��E動コミット、ロールバック�E�E*
- ✁E**自動テスト実衁E*
- ✁E**リスク評価**
- ✁E**修正履歴の記録**

### 3.2 主な機�E

#### コード�Eース全体�E解极E

```python
from advanced_self_modifier import AdvancedSelfModifier

modifier = AdvancedSelfModifier(api_key="YOUR_API_KEY", git_enabled=True)
codebase_info = modifier.analyze_codebase()
```

#### 修正計画の立桁E

```python
plan = modifier.plan_modifications(
    request="すべてのログメチE��ージを日本語に統一してください",
    codebase_info=codebase_info
)

print(f"修正計画: {plan['summary']}")
print(f"リスクレベル: {plan['risk_level']}")
print(f"修正対象ファイル: {len(plan['files_to_modify'])}倁E)
```

#### 修正の実衁E

```python
success = modifier.execute_modifications(plan)
if success:
    print("修正が完亁E��ました")
else:
    print("修正が失敗しました�E��E動ロールバック済み�E�E)
```

#### ワンスチE��プで自己改喁E

```python
success = modifier.self_improve("パフォーマンスを改喁E��てください")
```

### 3.3 Git連携

#### 自動コミッチE

修正前後に自動的にGitコミットを作�Eします、E

```
git log --oneline
a1b2c3d Self-modification: すべてのログメチE��ージを日本語に統一
d4e5f6g Before self-modification
```

#### ロールバック

チE��トが失敗した場合、�E動的にバックアチE�Eから復允E��ます、E

### 3.4 リスク評価

| リスクレベル | 説昁E| 動佁E|
| :--- | :--- | :--- |
| **low** | 安�Eな修正 | 自動実衁E|
| **medium** | 注意が忁E��E| 自動実衁E+ 警呁E|
| **high** | 危険な修正 | 実行をブロチE�� |

### 3.5 修正履歴

すべての修正は`self_modification_history.json`に記録されます、E

```json
[
  {
    "timestamp": "2024-02-21T10:30:00",
    "summary": "すべてのログメチE��ージを日本語に統一",
    "risk_level": "low",
    "modified_files": ["src/memory.py", "src/executor.py"],
    "backup_path": "/home/pi/BCNOFNe_v2/backups/20240221_103000",
    "success": true
  }
]
```

### 3.6 ファイル構�E

```
src/
└── advanced_self_modifier.py    # 高度な自己進化モジュール

backups/
├── 20240221_103000/             # バックアチE�E�E�タイムスタンプ！E
━E  └── src/
━E      ├── memory.py
━E      └── executor.py
└── ...

.git/                            # Gitリポジトリ
self_modification_history.json   # 修正履歴
```

### 3.7 使用侁E

```python
from advanced_self_modifier import AdvancedSelfModifier

# 初期匁E
modifier = AdvancedSelfModifier(
    api_key=os.getenv("OPENAI_API_KEY"),
    project_dir="/home/pi/BCNOFNe_v2",
    git_enabled=True
)

# 自己改喁E
success = modifier.self_improve(
    "すべての関数にtype hintsを追加してください"
)

if success:
    print("自己改喁E��完亁E��ました")
    print("変更はGitにコミットされました")
else:
    print("自己改喁E��失敗しました")
```

---

## 4. シスチE��統吁E

### 4.1 AIエージェントとの統吁E

新しい機�EはAIエージェント�EコアシスチE��に統合されてぁE��す、E

#### ベクトルチE�Eタベ�Eスの利用

```python
# agent_core.py冁E
from vector_db import VectorDatabase

class AutonomousAgent:
    def __init__(self):
        # ...
        self.vector_db = VectorDatabase(
            db_type="chromadb",
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def remember(self, text: str, metadata: dict):
        """長期記�Eに保孁E""
        self.vector_db.add(text, metadata)
    
    def recall(self, query: str, n_results: int = 5):
        """長期記�Eから検索"""
        return self.vector_db.search(query, n_results)
```

#### 自動テスト生成�E利用

```python
# 自己改喁E��に自動的にチE��トを生�E
from test_generator import TestGenerator

generator = TestGenerator(api_key=os.getenv("OPENAI_API_KEY"))
generator.generate_tests_for_directory(Path("src"))
```

#### 高度な自己進化�E利用

```python
# JSONレスポンスに追加
{
  "say": "コードを改喁E��まぁE,
  "advanced_self_improve": {
    "enabled": true,
    "request": "すべての関数にdocstringを追加してください"
  }
}
```

### 4.2 依存関俁E

新しい機�Eを使用するには、以下�Eパッケージが忁E��です、E

```bash
pip3 install -r requirements_advanced.txt
```

---

## 5. パフォーマンスと制陁E

### 5.1 パフォーマンス

| 機�E | 処琁E��閁E| メモリ使用釁E|
| :--- | :--- | :--- |
| ベクトルチE�Eタベ�Eス�E�追加�E�E| 、E私E| 、E0MB |
| ベクトルチE�Eタベ�Eス�E�検索�E�E| 、E.5私E| 、E0MB |
| 自動テスト生戁E| 、E0私Eファイル | 、E00MB |
| 高度な自己進匁E| 、E0私E修正 | 、E00MB |

### 5.2 制陁E

- **OpenAI API**: 埋め込み生�Eとコード生成にOpenAI APIを使用するため、APIキーが忁E��です、E
- **Gitインスト�Eル**: Git連携を使用する場合、Gitがインスト�EルされてぁE��忁E��があります、E
- **チE��スク容釁E*: ベクトルチE�Eタベ�EスとバックアチE�EにチE��スク容量が忁E��です、E

---

## 6. トラブルシューチE��ング

### 6.1 ChromaDBが起動しなぁE

```bash
# chromadbを�Eインスト�Eル
pip3 install --upgrade chromadb
```

### 6.2 FAISSがインスト�EルできなぁE

```bash
# ARM64版�EFAISSをインスト�Eル
pip3 install faiss-cpu
```

### 6.3 Gitコミットが失敗すめE

```bash
# Gitの初期設宁E
git config --global user.name "Autonomous AI"
git config --global user.email "ai@localhost"
```

---

**以上で、E��度な機�Eの技術仕様書は終わりです、E*
