# リリースノ�EチEv2.3 - LINE制御機�E追加

**リリース日**: 2026年2朁E3日  
**バ�Eジョン**: v2.3 (LINE Control Update)

---

## 🎯 主な新機�E

### LINEからAIエージェントを制御

LINEから以下�EコマンドでAIエージェントを停止・再開できるようになりました、E

| コマンチE| 動佁E| 返信侁E|
|---------|------|--------|
| `停止`, `ストップ`, `stop` | AIエージェントを停止 | ⏹�E�EAIエージェントを停止しました |
| `再開`, `起動`, `start` | AIエージェントを起勁E| 🚀 AIエージェントを起動しました |
| `状態`, `スチE�Eタス`, `status` | 状態を確誁E| ✁EAIエージェンチE 稼働中 |

**使用侁E*:
1. LINEで「停止」と送信 ↁEAIエージェントが停止
2. LINEで「�E開」と送信 ↁEAIエージェントが起勁E
3. LINEで「状態」と送信 ↁE現在の状態を確誁E

---

## 🔧 技術的な変更

### 1. LINE Botサーバ�Eの独立化

**変更剁E*:
- AIエージェントとLINE Botが同じ�Eロセスで動佁E
- AIを停止するとLINE Botも停止

**変更征E*:
- LINE Botサーバ�Eが独立したsystemdサービスとして常時稼僁E
- AIエージェント�Eみ停止・起動可能
- LINEからのコマンドをぁE��でも受信可能

### 2. sudoers設定�E追加

piユーザーがパスワードなしで`systemctl`コマンドを実行できるようになりました、E

**許可されたコマンチE*:
- `sudo systemctl start autonomous-ai.service`
- `sudo systemctl stop autonomous-ai.service`
- `sudo systemctl restart autonomous-ai.service`
- `sudo systemctl status autonomous-ai.service`

**セキュリチE��**:
- `autonomous-ai.service`の操作�Eみ許可
- 他�Eサービスや`sudo su`などは許可してぁE��せん

### 3. line_bot.pyの機�E追加

**追加されたメソチE��**:
- `_stop_ai_service()`: AIエージェントを停止
- `_start_ai_service()`: AIエージェントを起勁E
- `_check_ai_service_status()`: 状態を確誁E

**変更されたメソチE��**:
- `handle_message()`: 特別なコマンドを処琁E

---

## 📦 新規ファイル

| ファイル | 説昁E|
|---------|------|
| `systemd/autonomous-ai-sudoers` | sudoers設定ファイル |
| `docs/LINE_CONTROL_SETUP.md` | LINE制御機�EのセチE��アチE�EガイチE|
| `RELEASE_NOTES_V2_3.md` | こ�Eリリースノ�EチE|

---

## 🚀 アチE�Eグレード方況E

### 既存シスチE��からのアチE�EグレーチE

```bash
# シスチE��を停止
sudo systemctl stop autonomous-ai.service
sudo systemctl stop line-bot.service

# 新しいファイルで上書ぁE
cd /home/pi
unzip -o autonomous_ai_system_v2_3_line_control.zip

# .envファイルを維持E
cp /home/pi/BCNOFNe_v2/.env /home/pi/BCNOFNe_v2/.env

# sudoers設定をインスト�Eル
sudo cp /home/pi/BCNOFNe_v2/systemd/autonomous-ai-sudoers /etc/sudoers.d/autonomous-ai
sudo chmod 0440 /etc/sudoers.d/autonomous-ai
sudo visudo -c -f /etc/sudoers.d/autonomous-ai

# systemdサービスを更新
sudo cp /home/pi/BCNOFNe_v2/systemd/*.service /etc/systemd/system/
sudo systemctl daemon-reload

# サービスを起勁E
sudo systemctl start line-bot.service
sudo systemctl start autonomous-ai.service

# 状態確誁E
sudo systemctl status line-bot.service
sudo systemctl status autonomous-ai.service
```

### 新規インスト�Eル

`docs/LINE_CONTROL_SETUP.md`を参照してください、E

---

## ✁E動作確誁E

### 1. 状態確誁E

LINEで「状態」と送信:

**期征E��れる返信**:
```
✁EAIエージェンチE 稼働中

停止するには「停止」と送信してください、E
```

### 2. 停止チE��チE

LINEで「停止」と送信:

**期征E��れる返信**:
```
⏹�E�EAIエージェントを停止しました

再開するには「�E開」と送信してください、E
```

Discordで停止通知が送信されることを確認、E

### 3. 再開チE��チE

LINEで「�E開」と送信:

**期征E��れる返信**:
```
🚀 AIエージェントを起動しました

数秒後に動作を開始します、E
```

Discordで起動通知が送信されることを確認、E

---

## 🐛 修正されたバグ

- **v2.2**: LINEで「停止」と送信しても、目標として設定されるだけで停止しなかっぁE
- **v2.1**: シスチE��起動通知が無限ループで送信されめE
- **v2.0**: LINEコマンド読み取りエラー�E�Esonモジュール未インポ�Eト！E

---

## 📚 ドキュメンチE

- [LINE制御機�EセチE��アチE�Eガイド](docs/LINE_CONTROL_SETUP.md)
- [LINE BotセチE��アチE�Eガイド](docs/LINE_BOT_SETUP.md)
- [インスト�Eルガイド](INSTALL_GUIDE.md)
- [ユーザーマニュアル](USER_MANUAL.md)

---

## 🔮 今後�E予宁E

- [ ] Discord Botによる制御機�E�E�ユーザーリクエストにより中止�E�E
- [ ] 褁E��ユーザー対忁E
- [ ] WebhookのセキュリチE��強匁E
- [ ] スケジュール実行機�E

---

## 🙏 謝辁E

こ�EアチE�EチE�Eト�E、ユーザーからのフィードバチE��に基づぁE��実裁E��れました。ありがとぁE��ざいます！E

---

## 📝 変更履歴

- **v2.3**: LINE制御機�E追加
- **v2.2**: LINEコマンド読み取りエラー修正
- **v2.1**: 無限ループ問題修正
- **v2.0**: LINE Bot自動起動、Discord通知詳細匁E
- **v1.0**: 初回リリース
