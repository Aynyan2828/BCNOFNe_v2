# リリースノ�EチEv2.0

## 更新日: 2026年2朁E3日

## 主な変更点

### 1. LINE Bot自動起動機�Eの追加

**問顁E*: LINE Botサーバ�Eが手動起動�Eみで、シスチE��再起動時に自動起動しなぁE

**解決筁E*:
- `systemd/line-bot.service`を追加
- LINE Botサーバ�Eがsystemdサービスとして自動起勁E
- ngrokとの連携により、Webhookが常時動佁E

**ファイル**:
- `systemd/line-bot.service` (新要E
- `docs/LINE_BOT_SETUP.md` (新要E

### 2. ngrok自動起動機�Eの追加

**問顁E*: Webhookに忁E��な公開HTTPS URLを手動で設定する忁E��がある

**解決筁E*:
- `systemd/ngrok.service`を追加
- ngrokがsystemdサービスとして自動起勁E
- LINE Bot Webhookへの公開アクセスが可能

**ファイル**:
- `systemd/ngrok.service` (新要E

### 3. Discord通知の詳細度向丁E

**問顁E*: Discordログが「実行コマンチE なし」「�E劁E 0 / 失敁E 0」と表示され、AIが何をしてぁE��のか不�E

**解決筁E*:
- `discord_notifier.py`の`send_execution_log`メソチE��に`thinking`パラメータを追加
- AIの思老E�Eロセス�E�Esay`フィールド）を表示
- 実際に実行したコマンドと結果を表示

**変更ファイル**:
- `src/discord_notifier.py`
- `src/agent_core.py`
- `src/main.py`

**改喁E��E*:
```
📊 実行ログ #30

目樁E 抽出した不整合�E抜け漏れ詳細を解析し、改喁E��抽出允E��ータとの突合を進める、E

🧠 AIの思老E
filtered_analysis.txtの冁E��を解析し、正規表現ごとに改喁E��詳細を構造化して具体的実施策リスト�E原案を作�Eする、E

実行コマンチE
```bash
cat /path/to/filtered_analysis.txt
```

実行結果:
✁E成功: 1 / ❁E失敁E 0
```

### 4. LINEからのコマンド受信機�Eの統吁E

**問顁E*: LINEで目標設定しても返事がなく、シスチE��が反応しなぁE

**解決筁E*:
- `main.py`に`check_line_commands`メソチE��を追加
- LINEから送信されたメチE��ージを`/home/pi/BCNOFNe_v2/commands/user_commands.jsonl`から読み取り
- エージェント�E目標！Ecurrent_goal`�E�を自動更新
- 確認通知をLINEとDiscordに送信

**変更ファイル**:
- `src/main.py`

**動作フロー**:
1. ユーザーがLINEでメチE��ージを送信
2. LINE Botサーバ�Eが受信して`user_commands.jsonl`に保孁E
3. メインシスチE��が定期皁E��`user_commands.jsonl`をチェチE��
4. 新しいコマンドがあれば目標を更新
5. 確認通知をLINEとDiscordに送信

### 5. .env読み込み処琁E�E修正

**問顁E*: `line_bot.py`が環墁E��数を読み込めず、`ValueError: LINE認証惁E��が設定されてぁE��せん`エラーが発甁E

**解決筁E*:
- `line_bot.py`に`load_dotenv()`を追加
- `.env`ファイルのパスを�E動検�E
- 代替パス�E�E/home/pi/BCNOFNe_v2/.env`�E�もサポ�EチE

**変更ファイル**:
- `src/line_bot.py`

### 6. Webhookエンド�Eイント�E統一

**問顁E*: `line_bot.py`のエンド�Eイントが`/callback`だが、ngrokのスクリーンショチE��では`/webhook`にリクエストが来てぁE��

**解決筁E*:
- エンド�Eイントを`/webhook`に統一

**変更ファイル**:
- `src/line_bot.py`

### 7. エージェント実行履歴の保孁E

**問顁E*: エージェント�E実行�E容が通知に含まれてぁE��ぁE

**解決筁E*:
- `agent_core.py`に実行履歴を保存する属性を追加
  - `last_commands`: 実行したコマンド�EリスチE
  - `last_results`: 実行結果のリスチE
  - `last_thinking`: AIの思老E�Eロセス
  - `last_action`: 最後�Eアクション

**変更ファイル**:
- `src/agent_core.py`

## インスト�Eル方況E

### 新規インスト�Eル

1. ZIPファイルを解凁E
2. `INSTALL_GUIDE.md`に従ってインスト�Eル
3. `docs/LINE_BOT_SETUP.md`に従ってLINE BotとngrokをセチE��アチE�E

### 既存シスチE��からのアチE�EグレーチE

```bash
# 既存シスチE��を停止
sudo systemctl stop autonomous-ai.service

# ファイルをバチE��アチE�E
cp -r /home/pi/BCNOFNe_v2 /home/pi/BCNOFNe_v2.backup

# 新しいファイルで上書ぁE
cd /home/pi
unzip autonomous_ai_system_v2_with_linebot.zip
cd BCNOFNe_v2

# .envファイルをコピ�E�E�既存�E設定を維持E��E
cp /home/pi/BCNOFNe_v2/.env .env

# LINE BotとngrokのセチE��アチE�E
# docs/LINE_BOT_SETUP.mdを参照

# シスチE��を�E起勁E
sudo systemctl daemon-reload
sudo systemctl start autonomous-ai.service
sudo systemctl start ngrok.service
sudo systemctl start line-bot.service
```

## 動作確誁E

### 1. シスチE��が起動してぁE��か確誁E

```bash
sudo systemctl status autonomous-ai.service
sudo systemctl status ngrok.service
sudo systemctl status line-bot.service
```

### 2. Discordで詳細ログを確誁E

Discordの`#ai-notifications`チャンネルで以下�Eような詳細ログが表示されることを確認！E

```
📊 実行ログ #30

目樁E シスチE��の状態確誁E

🧠 AIの思老E
シスチE��のチE��スク使用量とメモリ使用量を確認すめE

実行コマンチE
```bash
df -h
```

実行結果:
✁E成功: 1 / ❁E失敁E 0
```

### 3. LINEで目標設定をチE��チE

LINEで以下�EメチE��ージを送信�E�E
```
ラズパイのCPU温度を確認して
```

数秒後に以下�E返信が来ることを確認！E
```
✁E目標を設定しました:
ラズパイのCPU温度を確認して
```

Discordでも以下�E通知が来ることを確認！E
```
📨 LINEから新しい目標を受信:
ラズパイのCPU温度を確認して
```

## トラブルシューチE��ング

詳細は`docs/LINE_BOT_SETUP.md`の「トラブルシューチE��ング」セクションを参照してください、E

## 既知の問顁E

- ngrokの無料�Eランは8時間でセチE��ョンが�E断されます。�E断後�E自動的に再接続されますが、URLが変更されるため、LINE Developers ConsoleでWebhook URLを更新する忁E��があります、E
- LINE Bot SDK v2を使用してぁE��すが、v3への移行が推奨されてぁE��す（非推奨警告が表示されます）、E

## 今後�E改喁E��宁E

- LINE Bot SDK v3への移衁E
- Tailscale + Caddyによる固定URL対忁E
- Webhookの自動URL更新機�E
- より詳細な実行ログ�E�コマンド�E力�E一部を含める�E�E

## サポ�EチE

問題が発生した場合�E、以下�Eログを確認してください�E�E

```bash
# メインシスチE��のログ
sudo journalctl -u autonomous-ai.service -n 100

# LINE Botのログ
sudo journalctl -u line-bot.service -n 100

# ngrokのログ
sudo journalctl -u ngrok.service -n 100
```

## ライセンス

MIT License�E�詳細は`LICENSE`ファイルを参照�E�E
