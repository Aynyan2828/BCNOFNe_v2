# AI自動ファイル整琁E& Tailscale統吁E- 技術仕様書

---

## 概要E

こ�Eドキュメントでは、完�E自律型AIシスチE��に追加された以下�E機�EにつぁE��説明します、E

1. **AI自動ファイル整琁E���E** - ファイルの冁E��を解析して自動�E類�E整琁E
2. **Tailscale統吁E* - 外�E先から安�EにRaspberry Piにアクセス

---

## 1. AI自動ファイル整琁E���E

### 1.1 概要E

AIがファイルの冁E��を理解して、�E動的に刁E���E整琁E��る機�Eです。画像、ドキュメント、E��楽、動画などを適刁E��フォルダに振り�Eけます、E

### 1.2 主な機�E

#### ファイルタイプ�E自動検�E

MIMEタイプに基づぁE��、ファイルを以下�EカチE��リに刁E��します、E

| メインカチE��リ | サブカチE��リ | 説昁E|
| :--- | :--- | :--- |
| **images** | landscape, people, food, animals, objects, screenshots, other | 画像ファイル |
| **documents** | work, personal, study, finance, receipts, other | ドキュメンチE|
| **music** | rock, pop, classical, jazz, electronic, other | 音楽ファイル |
| **videos** | movies, tutorials, recordings, other | 動画ファイル |
| **archives** | backups, downloads, other | アーカイブファイル |

#### 画像�E自動�E顁E

- **ファイル名解极E*: ファイル名から�E容を推測
- **スクリーンショチE��検�E**: "screenshot"めEscreen"を含むファイルを�E動検�E

#### ドキュメント�E自動�E顁E

- **ファイル名解极E*: "invoice", "receipt", "work", "study"などのキーワードを検�E
- **チE��スト�E容解极E*: GPT-4を使ってチE��スト�E冁E��を�E顁E

#### 重褁E��ァイルの検�Eと削除

- **SHA256ハッシュ**: ファイルのハッシュ値を計箁E
- **自動削除**: 重褁E��ァイルを検�Eして自動削除
- **履歴記録**: 削除されたファイルの惁E��を記録

### 1.3 ファイル構�E

```
src/
└── ai_file_organizer.py      # AI自動ファイル整琁E��ジュール

nas/
└── organized/                 # 整琁E���EチE��レクトリ
    ├── images/
    ━E  ├── landscape/
    ━E  ├── people/
    ━E  ├── food/
    ━E  └── ...
    ├── documents/
    ━E  ├── work/
    ━E  ├── personal/
    ━E  └── ...
    └── duplicates.json        # 重褁E��ァイル記録
```

### 1.4 使用侁E

#### 単一ファイルの整琁E

```python
from ai_file_organizer import AIFileOrganizer
from pathlib import Path

# 初期匁E
organizer = AIFileOrganizer(api_key=os.getenv("OPENAI_API_KEY"))

# ファイルを整琁E
result = organizer.organize_file(Path("/home/pi/Downloads/photo.jpg"))
print(result)
# {
#   "file": "/home/pi/Downloads/photo.jpg",
#   "success": True,
#   "action": "move",
#   "destination": "/home/pi/BCNOFNe_v2/nas/organized/images/landscape/photo.jpg",
#   "category": "images/landscape"
# }
```

#### チE��レクトリ全体�E整琁E

```python
# チE��レクトリ全体を整琁E��ドライラン�E�E
stats = organizer.organize_directory(
    target_dir=Path("/home/pi/Downloads"),
    recursive=True,
    dry_run=True  # 実際には移動しなぁE
)

print(stats)
# {
#   "total": 150,
#   "success": 145,
#   "failed": 5,
#   "duplicates": 20,
#   "moved": 125,
#   "categories": {
#     "images/landscape": 30,
#     "documents/work": 25,
#     ...
#   }
# }
```

#### 実際に整琁E��実衁E

```python
# ドライランをオフにして実衁E
stats = organizer.organize_directory(
    target_dir=Path("/home/pi/Downloads"),
    recursive=True,
    dry_run=False  # 実際に移動すめE
)
```

#### 整琁E��況�E統計を取征E

```python
stats = organizer.get_statistics()
print(stats)
# {
#   "total_files": 500,
#   "categories": {
#     "images": {
#       "landscape": 80,
#       "people": 50,
#       ...
#     },
#     "documents": {
#       "work": 100,
#       "personal": 70,
#       ...
#     }
#   },
#   "duplicates_count": 45
# }
```

### 1.5 AIエージェントとの統吁E

AIエージェント�EJSONレスポンスに追加:

```json
{
  "say": "ファイルを整琁E��まぁE,
  "organize_files": {
    "enabled": true,
    "target_dir": "/home/pi/Downloads",
    "dry_run": false
  }
}
```

### 1.6 自動整琁E��ケジュール

定期皁E��自動整琁E��実行する設宁E

```bash
# cronで毎日午前3時に実衁E
0 3 * * * python3 /home/pi/BCNOFNe_v2/src/ai_file_organizer.py
```

---

## 2. Tailscale統吁E

### 2.1 概要E

Tailscaleを統合することで、外�E先からRaspberry Piに安�Eにアクセスできます。VPN不要でプライベ�EトネチE��ワークを構築します、E

### 2.2 主な機�E

#### Tailscaleのインスト�Eル

```python
from tailscale_manager import TailscaleManager

manager = TailscaleManager()

# インスト�Eル
if manager.install():
    print("✁Eインスト�Eル完亁E)
```

#### Tailscaleの起勁E

```python
# 起動（�E回�E認証が忁E��E��E
if manager.start():
    print("✁E起動完亁E)

# IPアドレスを取征E
ip_address = manager.get_ip_address()
print(f"Tailscale IP: {ip_address}")
```

#### スチE�Eタスの取征E

```python
status = manager.get_status()
print(status)
# {
#   "installed": True,
#   "running": True,
#   "ip_address": "100.x.x.x",
#   "hostname": "raspberry-pi",
#   "peers": 3
# }
```

#### 接続されてぁE��ピアの一覧

```python
peers = manager.get_peers()
for peer in peers:
    print(f"{peer['hostname']} ({peer['ip_address']}) - {'オンライン' if peer['online'] else 'オフライン'}")
```

#### Exit Nodeの有効匁E

```python
# Raspberry PiをExit Nodeとして使用
if manager.enable_exit_node():
    print("✁EExit Node有効匁E)
```

#### Tailscale SSHの有効匁E

```python
# Tailscale経由でSSH接続を有効匁E
if manager.enable_ssh():
    print("✁ESSH有効匁E)
```

### 2.3 ファイル構�E

```
src/
└── tailscale_manager.py       # Tailscale管琁E��ジュール

scripts/
└── install_tailscale.sh       # Tailscaleインスト�Eルスクリプト

tailscale_config.json          # Tailscale設定ファイル
```

### 2.4 インスト�Eル手頁E

#### 方況E: インスト�Eルスクリプトを使用

```bash
cd /home/pi/BCNOFNe_v2/scripts
sudo ./install_tailscale.sh
```

スクリプトが以下を自動的に実行しまぁE
1. TailscaleのダウンローチE
2. インスト�Eル
3. 起動（オプション�E�E
4. スチE�Eタス表示

#### 方況E: Pythonモジュールを使用

```python
from tailscale_manager import TailscaleManager

manager = TailscaleManager()

# インスト�Eル
manager.install()

# 起勁E
manager.start()

# スチE�Eタス確誁E
status = manager.get_status()
print(f"Tailscale IP: {status['ip_address']}")
```

### 2.5 外�E先から�Eアクセス方況E

#### SSH接綁E

```bash
# Tailscale IPアドレスを使用
ssh pi@100.x.x.x
```

#### NASへのアクセス

```bash
# Sambaを使用
smb://100.x.x.x/nas
```

#### LINE Botからの操佁E

外�E先からLINE Botを使ってAIに持E��を送信できまぁE

```
「ファイルを整琁E��て、E
「シスチE��の状態を教えて、E
「温度は何度?、E
```

### 2.6 セキュリチE��

Tailscaleは以下�EセキュリチE��機�Eを提供しまぁE

- ✁E**エンドツーエンド暗号匁E* - すべての通信が暗号匁E
- ✁E**ゼロトラストネチE��ワーク** - チE��イスごとに認証
- ✁E**ファイアウォール不要E* - NAT越えを�E動�E琁E
- ✁E**アクセス制御** - チE��イスごとにアクセス権限を設宁E

### 2.7 AIエージェントとの統吁E

AIエージェント�EJSONレスポンスに追加:

```json
{
  "say": "Tailscaleの状態を確認しまぁE,
  "tailscale": {
    "action": "status"
  }
}
```

利用可能なアクション:
- `status`: スチE�Eタスを取征E
- `start`: 起勁E
- `stop`: 停止
- `get_ip`: IPアドレスを取征E
- `get_peers`: ピア一覧を取征E

---

## 3. シスチE��統吁E

### 3.1 AIエージェントとの統吁E

新しい機�EはAIエージェント�EコアシスチE��に統合されてぁE��す、E

#### AI自動ファイル整琁E�E利用

```python
# agent_core.py冁E
from ai_file_organizer import AIFileOrganizer

class AutonomousAgent:
    def __init__(self):
        # ...
        self.file_organizer = AIFileOrganizer(
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def organize_files(self, target_dir: str, dry_run: bool = False):
        """ファイルを整琁E""
        stats = self.file_organizer.organize_directory(
            target_dir=Path(target_dir),
            dry_run=dry_run
        )
        return stats
```

#### Tailscaleの利用

```python
# agent_core.py冁E
from tailscale_manager import TailscaleManager

class AutonomousAgent:
    def __init__(self):
        # ...
        self.tailscale = TailscaleManager()
    
    def get_tailscale_status(self):
        """Tailscaleの状態を取征E""
        return self.tailscale.get_status()
```

### 3.2 LINE Botとの連携

外�E先からLINE Botを使って操佁E

```python
# line_bot.py冁E
@app.route("/webhook", methods=["POST"])
def webhook():
    # ...
    
    if "ファイル整琁E in message:
        # ファイルを整琁E
        stats = agent.organize_files("/home/pi/Downloads")
        reply = f"ファイルを整琁E��ました: {stats['moved']}個移勁E
    
    elif "Tailscale" in message:
        # Tailscaleの状態を取征E
        status = agent.get_tailscale_status()
        reply = f"Tailscale IP: {status['ip_address']}"
```

### 3.3 自動化

#### 定期皁E��ファイル整琁E

```bash
# cronで毎日午前3時に実衁E
0 3 * * * python3 /home/pi/BCNOFNe_v2/src/ai_file_organizer.py
```

#### Tailscaleの自動起勁E

systemdサービスとして登録:

```bash
sudo systemctl enable tailscaled
sudo systemctl start tailscaled
```

---

## 4. パフォーマンスと制陁E

### 4.1 パフォーマンス

| 機�E | 処琁E��閁E| メモリ使用釁E|
| :--- | :--- | :--- |
| AI自動ファイル整琁E��Eファイル�E�E| 、E私E| 、E00MB |
| AI自動ファイル整琁E��E00ファイル�E�E| 、E刁E| 、E50MB |
| Tailscale起勁E| 、E0私E| 、E0MB |
| TailscaleスチE�Eタス取征E| 、E私E| 、E0MB |

### 4.2 制陁E

- **OpenAI API**: チE��スト�E類にOpenAI APIを使用するため、APIキーが忁E��です、E
- **TailscaleアカウンチE*: Tailscaleを使用するには、無料アカウントが忁E��です、E
- **チE��スク容釁E*: ファイル整琁E��チE��スク容量が忁E��です、E

---

## 5. トラブルシューチE��ング

### 5.1 AI自動ファイル整琁E

#### ファイルが移動されなぁE

```bash
# ドライランで確誁E
python3 src/ai_file_organizer.py

# ログを確誁E
journalctl -u autonomous-ai.service -f
```

#### 重褁E��ァイルが削除されなぁE

```bash
# 重褁E��ァイル記録を確誁E
cat /home/pi/BCNOFNe_v2/nas/organized/duplicates.json
```

### 5.2 Tailscale

#### Tailscaleが起動しなぁE

```bash
# スチE�Eタスを確誁E
sudo tailscale status

# ログを確誁E
sudo journalctl -u tailscaled -f
```

#### 認証エラー

```bash
# 再認証
sudo tailscale up
```

#### IPアドレスが取得できなぁE

```bash
# IPアドレスを確誁E
tailscale ip -4
```

---

## 6. 今後�E拡張桁E

### 6.1 AI自動ファイル整琁E

- ✁EGPT-4 Visionを使った画像�E高度な刁E��E
- ✁E音声ファイルの自動文字起こしと刁E��E
- ✁E動画ファイルのサムネイル生�Eと刁E��E
- ✁E自動タグ付け機�E

### 6.2 Tailscale

- ✁ETailscale Funnel�E��E開Webサーバ�E�E�E
- ✁ETailscale Serve�E��Eライベ�EチEebサーバ�E�E�E
- ✁EMagicDNS�E��Eスト名でアクセス�E�E
- ✁EACL�E�アクセス制御リスト！E

---

**以上で、AI自動ファイル整琁E& Tailscale統合�E技術仕様書は終わりです、E*
