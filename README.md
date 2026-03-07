# BCNOFNe�E��Eクノフネ！E 完�E自律型AIシスチE�� on Raspberry Pi 4B

[![GitHub stars](https://img.shields.io/github/stars/Aynyan2828/BCNOFNe_v2?style=social)](https://github.com/Aynyan2828/BCNOFNe_v2/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Aynyan2828/BCNOFNe_v2?style=social)](https://github.com/Aynyan2828/BCNOFNe_v2/network/members)
[![GitHub issues](https://img.shields.io/github/issues/Aynyan2828/BCNOFNe_v2)](https://github.com/Aynyan2828/BCNOFNe_v2/issues)
[![License: MIT](https://img.shields.io/github/license/Aynyan2828/BCNOFNe_v2)](./LICENSE)

****BCNOFNe�E��Eクノフネ！E* は、GPTを搭載した完�E自律型のパ�EソナルAIサーバ�Eです、E*

Raspberry Pi 4B上で24時間365日稼働し、�E律的に思老E�E行動し、E��期的な記�Eを持ち、外部サービスと連携しながら、厳格な課金制御の下で動作するAIシスチE��です、E

---

## 🌟 主な機�E

### 🧠 完�E自律型エージェンチE
- GPT-4がタスク計画、コマンド実行、評価、改喁E��自律的に行いまぁE
- 長期メモリ保存により、�E起動後も記�Eを保持しまぁE
- 自己修正機�Eにより、エラーから学習して改喁E��まぁE

### 🔄 自動�E起勁E& アチE�EチE�EチE
- systemdによる完�E自動化
- シャチE��ダウン征E0秒で自動起勁E
- クラチE��ュしても�E動復旧
- **自動アチE�EチE�Eトスクリプト搭輁E*: ワンコマンドで最新バ�Eジョンへの更新とサービス再起動！EEW!�E�E

### 🌐 外部連携
- **Discord**: シスチE��状況、メンチE��ンス惁E��をリアルタイム通知
- **LINE Bot**: スマ�EからAIに持E��を送信、Eunicorn採用による安定稼働！EEW!�E�E
- **ブラウザ操佁E*: Playwrightでウェブサイト�E自動操佁E
- **思老E�E朁E*: 長時間の処琁E��にAIの現在地をLINE通知�E�EEW!�E�E

### 💾 階層型ストレージ (NAS)
- SSD: 高速メインストレージ
- HDD: 大容量長期保存用NAS
- 未使用ファイルを�E動でSSD→HDDへ移勁E

### 💰 課金安�E制御�E�最重要E��E
- OpenAI API使用料をリアルタイム監要E
- 通常日: 200冁E��注意、E00冁E��自動停止
- 特別日�E�E, 6, 12, 18, 24, 30日目�E�E 500冁E��注意、E00冁E��警告、E000冁E��自動停止
- 課金前にLINEで確認を求め、許可なしで実行キャンセル

### 🧬 自己進化機�E�E�EEW�E�E��E
- **AIが�E身のソースコードを読み込み、バグ修正めE���E追加を�E律的に実衁E*
- GPT-4によるコード�E析と修正提桁E
- 自動バチE��アチE�E作�Eとロールバック機�E
- リスク評価による安�Eな自己改喁E
- 修正履歴の完�E記録

### 🧠 ベクトルチE�Eタベ�Eス�E�EEW�E�E��E
- **ChromaDB / FAISS**による長期記�Eの強匁E
- チE��スト�E意味皁E��類似検索
- 過去の経験と知識を効玁E��に検索
- 大規模チE�Eタにも対忁E

### 🧪 自動テスト生成！EEW�E�E��E
- **GPT-4がPythonコードから�E動的にユニットテストを生�E**
- 正常系・異常系・エチE��ケースを網羁E
- pytestフレームワークを使用
- 自己進化後�E品質保証

### 🚀 高度な自己進化！EEW�E�E��E
- **褁E��ファイルにまたがる修正**に対忁E
- **Git連携**�E��E動コミット、ロールバック�E�E
- 修正前後�E自動テスト実衁E
- コード�Eース全体�E解析と最適匁E

### 📁 AI自動ファイル整琁E��EEW�E�E��E
- **AIがファイルの冁E��を理解して自動�E類�E整琁E*
- 画像、ドキュメント、E��楽、動画を�E動仕�EぁE
- 重褁E��ァイルの検�Eと削除
- GPT-4によるチE��スト�E容の刁E��E

### 🌐 Tailscale統合！EEW�E�E��E
- **外�E先からRaspberry Piに安�Eにアクセス**
- VPN不要でプライベ�EトネチE��ワーク構篁E
- LINE Botと絁E��合わせて外�E先からAIに持E��
- OLEDにLAN IPとTailscale IPを同時表示�E�EEW!�E�E

### 🎙�E�EハイブリチE��音声シスチE���E�EEW�E�E��E
- **ナ�Eスロボ！Eoicevox�E�EÁEOpenAI TTS**の融合
- F15キーでシスチE��状態を詳細読み上げ�E�情報取得�E生�E・再生のレイチE��シをログ記録�E�E
- 独り言機�E�E�Eonologue�E��E搭輁E

---

## 📦 シスチE��構�E

```
autonomous_ai_system/
├── src/                          # ソースコーチE
━E  ├── main.py                   # メインプログラム
━E  ├── agent_core.py             # AIコアエージェンチE
━E  ├── memory.py                 # メモリ管琁E
━E  ├── self_modifier.py          # 自己コード修正�E�EEW!�E�E
━E  ├── executor.py               # コマンド実行エンジン
━E  ├── billing_guard.py          # 課金安�E制御
━E  ├── discord_notifier.py       # Discord通知
━E  ├── line_bot.py               # LINE Bot
━E  ├── browser_controller.py     # ブラウザ操佁E
━E  └── storage_manager.py        # ストレージ管琁E
├── systemd/                      # systemd設宁E
━E  └── autonomous-ai.service     # サービスファイル
├── requirements.txt              # Python依存パチE��ージ
├── .env.template                 # 環墁E��数チE��プレーチE
├── ARCHITECTURE.md               # シスチE��アーキチE��チャ設計書
├── INSTALL_GUIDE.md              # 詳細インスト�EルガイチE
└── README.md                     # こ�Eファイル
```

---

## 🚀 はじめに

こ�Eリポジトリは、Raspberry Pi 4B上で動作する完�E自律型AIサーバ�E「BCNOFNe�E��Eクノフネ）」�E全ソースコードとドキュメントを管琁E��てぁE��す、E

### 📖 まず�Eガイドを読もう�E�E

こ�EシスチE��は非常に多機�Eなため、まず�E以下�Eドキュメントを読むことを強く推奨します、E

- **[🚀 INSTALL_GUIDE_ULTIMATE.md](./INSTALL_GUIDE_ULTIMATE.md)**: **完�E初忁E��E��け�E趁E��細インスト�Eルガイド。ここから始めましょぁE��E*
- **[📖 USER_MANUAL.md](./USER_MANUAL.md)**: 日常皁E��運用方法やAIとの対話方法、E

## 🚀 クイチE��スタート（技術老E��け！E

### 忁E��なも�E

- **Raspberry Pi 4B** (RAM 4GB以上推奨)
- **SSD** (64GB以丁E
- **HDD** (1TB以上、任愁E
- **OpenAI APIキー**
- **Discord Webhook URL**
- **LINE Messaging API** (Channel Access Token, Channel Secret, User ID)

### インスト�Eル

詳細な手頁E�E **[INSTALL_GUIDE_ULTIMATE.md](./INSTALL_GUIDE_ULTIMATE.md)** を参照してください、E

```bash
# 1. プロジェクトをクローン
git clone https://github.com/Aynyan2828/BCNOFNe_v2.git
cd BCNOFNe_v2

# 2. 環墁E��数を設宁E
cp .env.template .env
nano .env  # APIキーなどを�E劁E

# 3. Docker Compose で一括起動（推奨�E�E
docker compose -f docker/compose.yml up --build -d

# 4. ログの確誁E
docker compose -f docker/compose.yml logs -f
```

### マニュアルインスト�Eル�E�Eockerを使わなぁE��合！E
```bash
# 1. 依存パチE��ージをインスト�Eル
pip3 install -r requirements.txt
playwright install chromium

# 2. systemdサービスを登録
sudo cp systemd/*.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable autonomous-ai.service line-bot.service
sudo systemctl start autonomous-ai.service line-bot.service
```

---

## 🔄 シスチE��の更新�E��E動アチE�EチE�Eト！E

新機�Eの追加めE��グ修正が含まれる最新バ�Eジョンへの更新は、同梱のアチE�EチE�Eトスクリプトで簡単に行えます、E

### 手動アチE�EチE�EチE
```bash
cd /home/pi/BCNOFNe_v2
chmod +x update_BCNOFNe.sh
sudo ./update_BCNOFNe.sh
```
こ�Eスクリプトを実行すると、最新のタグを取得し、環墁E��合わせて以下�E更新を�E動的に行います、E
- **Docker運用の場**: `docker compose up --build -d` による自動ビルドと再起動、E
- **systemd運用の場**: 依存関係！Eequirements.txt�E��E更新と、E��連サービスの `systemctl restart`、E

### 自動アチE�EチE�Eト�E設定！Eron�E�E
毎日深夁E時に自動でアチE�EチE�EトをチェチE��させるには、crontabに登録します、E

```bash
crontab -e
```
以下�E行を末尾に追記してください�E�E
```cron
0 4 * * * /home/pi/BCNOFNe_v2/update_BCNOFNe.sh >> /home/pi/BCNOFNe_v2/update.log 2>&1
```
```

---

## 📚 ドキュメント一覧

こ�Eプロジェクトには、�E忁E��E��ら上級老E��で、すべてのユーザーをサポ�Eトするため�E豊富なドキュメントが用意されてぁE��す、E

### 🚀 初忁E��E��けガイド！Eつ�E�E
1. **[RASPBERRY_PI_SETUP_GUIDE.md](./RASPBERRY_PI_SETUP_GUIDE.md)**: Raspberry Piの初期設宁E
2. **[SSH_IP_GUIDE.md](./SSH_IP_GUIDE.md)**: SSH接続とIPアドレスの確誁E
3. **[INSTALL_GUIDE_ULTIMATE.md](./INSTALL_GUIDE_ULTIMATE.md)**: BCNOFNeシスチE��のインスト�Eル
4. **[EXISTING_OS_GUIDE.md](./EXISTING_OS_GUIDE.md)**: 既存�ERaspberry Pi OSへの追加インスト�Eル

### 📚 コアシスチE��ドキュメンチE
5. **[USER_MANUAL.md](./USER_MANUAL.md)**: 取扱説明書�E�日常運用方法！E
6. **[ARCHITECTURE.md](./ARCHITECTURE.md)**: シスチE��アーキチE��チャ設計書
7. **[SELF_EVOLUTION.md](./SELF_EVOLUTION.md)**: 自己進化機�E技術仕様書

### 🔬 高度な機�EドキュメンチE
8. **[ADVANCED_FEATURES.md](./ADVANCED_FEATURES.md)**: 高度な機�E技術仕様書
9. **[AI_FILE_ORGANIZER_TAILSCALE.md](./AI_FILE_ORGANIZER_TAILSCALE.md)**: AI自動ファイル整琁E& Tailscale技術仕様書

### ⚙︁Eハ�EドウェアドキュメンチE
10. **[hardware/README_HARDWARE.md](./hardware/README_HARDWARE.md)**: OLED・ファン制御概要E
11. **[hardware/INSTALL_GUIDE_HARDWARE.md](./hardware/INSTALL_GUIDE_HARDWARE.md)**: インスト�EルガイチE

### 🤁Eコミュニティ
12. **[CONTRIBUTING.md](./CONTRIBUTING.md)**: プロジェクトへの貢献方況E

- **[INSTALL_GUIDE.md](./INSTALL_GUIDE.md)**: 初忁E��E��け詳細インスト�Eル手頁E���Eソースコード付き�E�E
- **[USER_MANUAL.md](./USER_MANUAL.md)**: 取扱説明書�E�日常皁E��運用方法！E
- **[ARCHITECTURE.md](./ARCHITECTURE.md)**: シスチE��アーキチE��チャ設計書
- **[SELF_EVOLUTION.md](./SELF_EVOLUTION.md)**: 自己進化機�E技術仕様書

---

## 🔒 セキュリチE��

こ�EシスチE��は強力な機�Eを持ち、インターネットに接続して自律的に動作するため、セキュリチE��には最大限�E注意を払ってください、E

- `.env` ファイルは絶対に公開しなぁE��ください
- SSHは強力なパスワードまた�E公開鍵認証を使用してください
- 課金監視機�Eを過信せず、OpenAI公式サイトでも定期皁E��利用額を確認してください
- AIが実行するコマンドを定期皁E��監視してください

詳細は **[INSTALL_GUIDE_ULTIMATE.md](./INSTALL_GUIDE_ULTIMATE.md)** のセキュリチE��に関するセクションを参照してください、E

---

## 🛠�E�EトラブルシューチE��ング

### サービスが起動しなぁE

```bash
# ログを確誁E
journalctl -u autonomous-ai.service -n 50

# 環墁E��数が正しく設定されてぁE��か確誁E
cat /home/pi/BCNOFNe_v2/.env

# 手動で起動してエラーを確誁E
cd /home/pi/BCNOFNe_v2/src
python3 main.py
```

### 課金が止まらなぁE

シスチE��が�E動停止しなぁE��合�E、手動で停止してください、E

```bash
sudo systemctl stop autonomous-ai.service
```

### LINEやDiscordに通知が来なぁE

- Webhook URLやAPIキーが正しいか確認してください
- ネットワーク接続を確認してください
- ログでエラーメチE��ージを確認してください

---

## 🤁E貢献

こ�Eプロジェクト�Eオープンソースです。バグ報告、機�E提案、ドキュメント�E改喁E��コード�E修正など、どんな形でも貢献を歓迎します、E

詳細は **[CONTRIBUTING.md](./CONTRIBUTING.md)** を参照してください、E

- ベクトルチE�Eタベ�Eス (ChromaDB, FAISS) の導�E
- マルチモーダル対忁E(GPT-4V)
- カレンダーAPI連携
- スマ�Eト�EームチE��イス制御
- 自動テスト生成機�E
- 自己進化�Eさらなる高度化（褁E��ファイルにまたがる修正、Git連携など�E�E

---

## 📜 ライセンス

MIT License

---

## 🙏 謝辁E

こ�Eプロジェクト�E、OpenAI、Raspberry Pi Foundation、そしてオープンソースコミュニティの素晴らしぁE�E果�E上に成り立ってぁE��す、E

---

**AIと共に、新しい可能性を探求してください�E�E*
