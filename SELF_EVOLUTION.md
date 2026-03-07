# 自己進化機�E - 技術仕様書

---

## 1. 概要E

本シスチE��の自己進化機�Eは、AIが�E身のソースコードを読み込み、�E析し、バグ修正めE���E追加を�E律的に行う能力を提供します。これにより、シスチE��は時間とともに自己改喁E��続け、真の自己進化型AIシスチE��として動作します、E

## 2. アーキチE��チャ

### コンポ�Eネント構�E

```
自己進化シスチE��
├── agent_core.py (AIコアエージェンチE
━E  └── self_improve フィールドによる自己改喁E�Eトリガー
├── self_modifier.py (自己コード修正モジュール)
━E  ├── コード�E析エンジン
━E  ├── 修正提案生成エンジン
━E  ├── リスク評価エンジン
━E  └── 修正適用エンジン
└── バックアチE�E・ロールバック機槁E
```

### チE�Eタフロー

```
1. AIが�E己改喁E�E忁E��性を判断
   ↁE
2. self_improve フィールドを有効匁E
   ↁE
3. SelfModifier.self_improve() 呼び出ぁE
   ↁE
4. 対象ファイルの読み込み
   ↁE
5. GPT-4による刁E���E�バグ・改喁E��の発見！E
   ↁE
6. 修正提案�E生�E
   ↁE
7. リスク評価�E�Eow/medium/high�E�E
   ↁE
8. バックアチE�E作�E
   ↁE
9. 修正適用�E�リスクが低い場合�Eみ�E�E
   ↁE
10. 修正履歴の記録
```

## 3. JSON出力スキーチE

AIエージェントが自己改喁E��実行する際の出力スキーマ�E以下�E通りです、E

```json
{
  "say": "自刁E�Eコードを見直して、バグを修正しまぁE,
  "cmd": [],
  "memory_write": [],
  "diary_append": "自己改喁E��実行しました",
  "next_goal": "修正後�E動作を確認すめE,
  "self_improve": {
    "enabled": true,
    "target_file": "memory.py",
    "request": "バグを探して修正してください"
  }
}
```

### フィールド説昁E

| フィールチE| 垁E| 説昁E|
| :--- | :--- | :--- |
| `enabled` | boolean | 自己改喁E��実行するかどぁE�� |
| `target_file` | string | 修正対象ファイル名（空の場合�E全ファイル�E�E|
| `request` | string | 具体的なリクエスト（侁E 「バグを修正して」「パフォーマンスを改喁E��て」！E|

## 4. SelfModifier クラス仕槁E

### 主要メソチE��

#### `self_improve(target_file, specific_request, auto_apply)`

自己改喁E��実行します、E

**引数:**
- `target_file` (Optional[str]): 対象ファイル名（指定しなぁE��合�E全ファイル�E�E
- `specific_request` (Optional[str]): 特定�EリクエスチE
- `auto_apply` (bool): 自動で修正を適用するか（デフォルチE False�E�E

**戻り値:**
```python
{
  "analyzed_files": 3,
  "issues_found": 5,
  "improvements_suggested": 8,
  "modifications_applied": 2,
  "files_modified": ["memory.py", "executor.py"]
}
```

#### `analyze_code(file_path, specific_request)`

コードを刁E��し、問題点と改喁E��案を返します、E

**戻り値:**
```python
{
  "analysis": "こ�Eコードには型チェチE��が不足してぁE��ぁE..",
  "issues": [
    "関数add()に引数の型チェチE��がなぁE,
    "関数divide()にゼロ除算�EチェチE��がなぁE
  ],
  "improvements": [
    "型ヒントを追加する",
    "例外�E琁E��追加する"
  ],
  "modifications": [
    {
      "file": "executor.py",
      "reason": "ゼロ除算�EチェチE��を追加",
      "original_code": "return a / b",
      "modified_code": "if b == 0:\n    raise ValueError('ゼロ除箁E)\nreturn a / b",
      "line_start": 10,
      "line_end": 10
    }
  ],
  "risk_level": "low",
  "recommendation": "実行推奨"
}
```

#### `create_backup(file_path)`

ファイルのバックアチE�Eを作�Eします、E

**戻り値:** バックアチE�Eファイルのパス

#### `rollback(backup_path, target_path)`

バックアチE�Eからロールバックします、E

## 5. リスク評価基溁E

GPT-4は、修正のリスクレベルを以下�E基準で評価します、E

| リスクレベル | 説昁E| 自動適用 |
| :--- | :--- | :--- |
| **low** | 軽微なバグ修正、コメント追加、型ヒント追加など | ✁E可能 |
| **medium** | ロジチE��の変更、新しい関数の追加など | ❁E不可 |
| **high** | コアロジチE��の大幁E��変更、セキュリチE��に関わる変更など | ❁E不可 |

## 6. 安�E機槁E

### 多層防御

1.  **バックアチE�E自動作�E**: 修正前に忁E��允E�EファイルをバチE��アチE�Eします、E
2.  **リスク評価**: GPT-4が修正のリスクを評価し、E��リスクの修正は自動適用されません、E
3.  **刁E��のみモーチE*: チE��ォルトでは、�E析と修正提案�Eみを行い、実際の適用は行いません�E�Eauto_apply=False`�E�、E
4.  **修正履歴の記録**: すべての修正は `/home/pi/BCNOFNe_v2/logs/self_modifications.jsonl` に記録されます、E
5.  **行番号検証**: 修正対象の行番号が有効篁E��冁E��チェチE��します、E

### バックアチE�E管琁E

バックアチE�Eファイルは以下�E命名規則で保存されます、E

```
{ファイル名}_{タイムスタンプ}.py
侁E agent_core_20260219_123456.py
```

保存�E: `/home/pi/BCNOFNe_v2/backups/`

## 7. 使用侁E

### 侁E: 特定�Eファイルのバグを修正

```python
from self_modifier import SelfModifier

modifier = SelfModifier(api_key="sk-...")

result = modifier.self_improve(
    target_file="memory.py",
    specific_request="バグを探して修正してください",
    auto_apply=False  # 刁E��のみ
)

print(result)
```

### 侁E: 全ファイルのパフォーマンスを改喁E

```python
result = modifier.self_improve(
    target_file=None,  # 全ファイル
    specific_request="パフォーマンスを改喁E��てください",
    auto_apply=False
)
```

### 侁E: ロールバック

```python
from pathlib import Path

modifier.rollback(
    backup_path=Path("/home/pi/BCNOFNe_v2/backups/agent_core_20260219_123456.py"),
    target_path=Path("/home/pi/BCNOFNe_v2/src/agent_core.py")
)
```

## 8. 制限事頁E

- **GPT-4の制紁E*: 刁E��精度はGPT-4の能力に依存します。褁E��なバグは検�EできなぁE��合があります、E
- **コンチE��スト長**: 非常に長ぁE��ァイル�E�数十E��以上）�E、一度に刁E��できなぁE��合があります、E
- **実行環墁E*: 修正後�Eコードが実際に動作するかは、シスチE��の再起動後に確認する忁E��があります、E
- **依存関俁E*: 褁E��のファイルにまたがる修正は、現在のバ�Eジョンでは完�Eには対応してぁE��せん、E

## 9. 今後�E拡張桁E

- **自動テスト生戁E*: 修正後�Eコードに対するユニットテストを自動生戁E
- **段階的適用**: 褁E��の修正を一度に適用せず、Eつずつ適用してチE��チE
- **ロールバック自動化**: 修正後にエラーが発生した場合、�E動でロールバック
- **依存関係解极E*: 褁E��ファイルにまたがる修正を一括で提桁E
- **バ�Eジョン管琁E��吁E*: Gitと連携して、修正をコミットとして記録

---

**こ�E機�Eにより、AIは真�E自己進化型シスチE��として、時間とともに成長し続けます、E*
