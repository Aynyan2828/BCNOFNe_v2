# BCNOFNeシスチE�� 完�Eインスト�EルガイチE- 究極牁E

---

## 🚀 ようこそ、未来の船長へ�E�E

こ�Eガイド�E、あなただけ�EAI搭載船 **BCNOFNe�E��Eクノフネ！E* を、大海原へと進水させるため�E、E*世界で一番詳しい航海図**です、E

**新品�ERaspberry Piから始める方**も、E*すでにお使ぁE�ERaspberry Piに追加インスト�Eルする方**も、どちらもこ�EガイチEつで完結します、E

パソコンが苦手な方でも、この手頁E��通りにコマンドをコピ�E�E�E�EーストしてぁE��だけで、誰でも簡単に、究極のパ�EソナルAIサーバ�Eを構築できます、E

### こ�Eガイド�E構�E�E��E4部�E�E

1.  **第1部: 母船の建造** - Raspberry Piの準備とセチE��アチE�E
2.  **第2部: 航海の準備** - SSH接続とIPアドレスの確誁E
3.  **第3部: BCNOFNeの進水** - AIシスチE��のインスト�Eルと起勁E
4.  **補謁E 既存OSへの追加インスト�Eル** - すでにお使ぁE�E方向け

さあ、一緒に未来への航海を始めましょぁE��E

---

## 第1部: 母船の建造 - Raspberry Piの準備

まず�E、BCNOFNeシスチE��の忁E��部となるRaspberry Piを準備します、E

> **💡 すでにお使ぁE�ERaspberry Piがある方へ**
> こ�E「第1部」と「第2部」�EスキチE�Eして、E*[補謁E 既存OSへの追加インスト�Eル](#補謁E既存osへの追加インスト�Eル)** に進んでください、E

> 詳しい手頁E�E、E*[📄 Raspberry Pi 完�EセチE��アチE�Eガイド](./RASPBERRY_PI_SETUP_GUIDE.md)** を参照してください、E

### 要紁E��チE��チE

1.  **忁E��なも�Eを揃える**
    - Raspberry Pi 4B (4GB以上推奨)
    - microSDカーチE(32GB以丁E
    - 電源アダプター (5V/3.0A)
    - PC

2.  **Raspberry Pi ImagerでOSを書き込む**
    - **OS**: `Raspberry Pi OS (Legacy, 64-bit) Lite`
    - **詳細設定で以下を有効匁E*: (趁E��要E��E
        - ✁E**SSHを有効匁E*
        - ✁E**ユーザー名とパスワードを設宁E* (侁E `pi` / `raspberry`)
        - ✁E**Wi-Fiを設宁E* (自宁E�EWi-Fi惁E��を�E劁E

3.  **Raspberry Piを起動すめE*
    - microSDカードを挿入し、E��源を接続します、E
    - 初回起動�E5刁E��ど征E��ます、E

---

## 第2部: 航海の準備 - SSH接続とIPアドレス

次に、あなた�EPCからRaspberry Piに乗り込み�E�ESH接続）、操縦桿を握ります、E

> 詳しい手頁E�E、E*[📄 SSH接続とIPアドレスの謎](./SSH_IP_GUIDE.md)** を参照してください、E

### 要紁E��チE��チE

1.  **Raspberry PiのIPアドレスを見つける**
    - **IPアドレス**とは、ネチE��ワーク上�E「住所」です、E
    - 自宁E�E**ルーターの管琁E��面**にログインして、`raspberrypi` とぁE��名前のチE��イスを探し、IPアドレス�E�侁E `192.168.1.15`�E�をメモします、E

2.  **PCからSSHで接続すめE*
    - **Windows**: コマンド�Eロンプトを起勁E
    - **Mac**: ターミナルを起勁E
    - 以下�Eコマンドを実行します、E

      ```bash
      ssh pi@192.168.1.15
      ```
      - `pi` は設定したユーザー名、`192.168.1.15` は調べたIPアドレスに置き換えてください、E

    - パスワードを聞かれたら、設定したパスワードを入力します。（画面には表示されません�E�E

3.  **シスチE��を最新化すめE*
    - 接続できたら、以下�Eコマンドを実行してシスチE��を最新の状態にします、E

      ```bash
      sudo apt update && sudo apt full-upgrade -y
      ```

---

## 第3部: BCNOFNeの進水 - AIシスチE��のインスト�Eル

ぁE��ぁE��、BCNOFNeシスチE��本体をインスト�Eルします。ここから�E、すべてのコマンドをSSH接続したターミナルで実行します、E

### スチE��チE: GitHubからのダウンローチE

1.  まず、`git` とぁE��チE�Eルをインスト�Eルします、E

    ```bash
    sudo apt install git -y
    ```

2.  GitHubからBCNOFNe v2の全ファイルをダウンロード（クローン�E�します、E

    ```bash
    git clone https://github.com/Aynyan2828/BCNOFNe_v2.git
    ```

3.  ダウンロードした�Eロジェクトディレクトリに移動します、E

    ```bash
    cd BCNOFNe_v2
    ```

### スチE��チE: Dockerでのインスト�Eル�E�推奨・最優先！E

BCNOFNe v2は、Dockerを使用することで褁E��なセチE��アチE�Eを�E動化し、安定した環墁E��動作します、E

1.  **DockerとDocker Composeのインスト�Eル**
    (未インスト�Eルの場合�E以下�Eコマンドを実行してください)

    ```bash
    curl -fsSL https://get.docker.com -o get-docker.sh
    sudo sh get-docker.sh
    sudo usermod -aG docker $USER
    # 一度ログアウトして再ログインするか、�E起動してください
    ```

2.  **環墁E��数の設宁E*
    APIキーなど、外部サービスと連携するための「秘寁E�E鍵」を設定します、E

    ```bash
    cp .env.template .env
    nano .env
    ```

    `OPENAI_API_KEY` などの忁E��な惁E��を�E力し、`Ctrl+X`, `Y`, `Enter` で保存します、E

3.  **シスチE��の起勁E*
    Docker Composeを使って、AIコア、LINE Bot、E��声エンジンなどを一括で起動します、E

    ```bash
    docker compose -f docker/compose.yml up --build -d
    ```

4.  **動作確誁E*
    ```bash
    docker compose -f docker/compose.yml ps
    docker compose -f docker/compose.yml logs -f
    ```

---

### スチE��チE: ホスチESへのインスト�Eル�E�上級老E��ぁE従来の方法！E

Dockerを使わずに直接インスト�Eルする場合�E、以下�E手頁E��行います、E

### スチE��チE: 環墁E��数の設宁E

APIキーなど、外部サービスと連携するための「秘寁E�E鍵」を設定します、E

1.  環墁E��数ファイルのチE��プレートをコピ�Eします、E

    ```bash
    cp .env.template .env
    ```

2.  `nano` とぁE��チE��ストエチE��タでファイルを開きます、E

    ```bash
    nano .env
    ```

3.  ファイルの冁E��が表示されます。矢印キーでカーソルを移動し、`=` の右側をあなた�E惁E��に書き換えてください、E

    ```ini
    # OpenAI APIキー (忁E��E
    OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

    # LINE Bot (任愁E
    LINE_CHANNEL_SECRET="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    LINE_CHANNEL_ACCESS_TOKEN="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

    # Discord Webhook URL (任愁E
    DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/xxxxxxxxxxxx/xxxxxxxxxxxxxxxxxx"

    # Tailscale 認証キー (任愁E
    TAILSCALE_AUTH_KEY="tskey-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    ```
    - **OPENAI_API_KEY**: [OpenAIのサイチE(https://platform.openai.com/api-keys)で取得したAPIキー、E
    - そ�E他�E、それぞれ�Eサービスで取得した情報を�E力します、E

4.  書き換えが終わったら、以下�E手頁E��保存して終亁E��ます、E
    - `Ctrl + X` を押ぁE
    - `Y` を押ぁE
    - `Enter` を押ぁE

### スチE��チE: ハ�Eドウェア設定！ELED・ファン�E�E

Mini Tower KitのOLEDとファンを有効化します、E

1.  Raspberry Piの設定ツールを起動します、E

    ```bash
    sudo raspi-config
    ```

2.  矢印キーで `3 Interface Options` を選択し、Enter、E
3.  `I5 I2C` を選択し、`<Yes>` を選択して有効化します、E
4.  再度 `3 Interface Options` を選択し、`P4 SPI` を選択して有効化します、E
5.  `Finish` を選択して設定を終亁E��ます。�E起動を求められたら `<Yes>` を選択します、E

### スチE��チE: 自動起動サービスの設宁E

Raspberry Piが起動するたびに、BCNOFNeシスチE��が�E動的に起動するよぁE��設定します、E

1.  **AIコアシスチE��のサービスを登録**

    ```bash
    sudo cp systemd/autonomous-ai.service /etc/systemd/system/
    ```
    また、毎日午前4時にBCNOFNeを更新するcronジョブを設定します、E
    ```bash
    (crontab -l 2>/dev/null; echo "0 4 * * * /home/pi/BCNOFNe_v2/update_BCNOFNe.sh >> /home/pi/BCNOFNe_v2/update.log 2>&1") | crontab -
    ```

2.  **OLED・ファン制御のサービスを登録**

    ```bash
    sudo cp systemd/oled-fan-controller.service /etc/systemd/system/
    ```

3.  **systemdに新しいサービスを認識させる**

    ```bash
    sudo systemctl daemon-reload
    ```

4.  **吁E��ービスを有効化する（�E動起動設定！E*

    ```bash
    sudo systemctl enable autonomous-ai.service
    sudo systemctl enable oled-fan-controller.service
    ```

### スチE��チE: Tailscaleのインスト�Eル�E�推奨�E�E

外�E先から安�Eにアクセスするために、Tailscaleをインスト�Eルします、E

```bash
cd scripts
sudo ./install_tailscale.sh
```
スクリプトの持E��に従い、表示されたURLにアクセスしてログイン認証を完亁E��せてください、E

---

## 🎉 進水�E�E- シスチE��の起動と確誁E

おめでとぁE��ざいます！すべての準備が整ぁE��した。いよいめECNOFNeシスチE��を進水させます、E

1.  Raspberry Piを�E起動します、E

    ```bash
    sudo reboot
    ```

2.  再起動後、数刁E��E��てから再度SSHで接続します、E

3.  **AIコアシスチE��の動作確誁E*

    ```bash
    sudo systemctl status autonomous-ai.service
    ```
    - `Active: active (running)` と緑色で表示されてぁE��ば成功です、E
    - ログを確認したい場吁E
      ```bash
      journalctl -u autonomous-ai.service -f
      ```
      (`Ctrl + C`で終亁E

4.  **OLED・ファン制御の動作確誁E*

    ```bash
    sudo systemctl status oled-fan-controller.service
    ```
    - こちらも `active (running)` となってぁE��ば成功です、E
    - ケースのOLED画面に、CPU温度などが表示されてぁE��はずです、E

5.  **Tailscaleの動作確誁E*

    ```bash
    tailscale ip -4
    ```
    - `100.x.x.x` のようなIPアドレスが表示されれ�E成功です、E

---

---

## 補謁E 既存OSへの追加インスト�Eル

「すでにRaspberry Piを使ってぁE��、OSもインスト�Eル済みだけど、BCNOFNeシスチE��を追加したぁE��、E

そんなあなた�E、ここからスタートです、E

> 詳しい手頁E�E、E*[📄 既存�ERaspberry Pi OSへのSSH有効化！E��加インスト�Eルガイド](./EXISTING_OS_GUIDE.md)** を参照してください、E

### 要紁E��チE��チE

1.  **SSHを有効化すめE*
    - もしSSHがまだ有効でなぁE��合、上記ガイドに従って有効化してください、E
    - **方法A**: モニターとキーボ�Eドで `sudo raspi-config` を実行する、E
    - **方法B**: PCでmicroSDカードに `ssh` とぁE��空ファイルを作�Eする、E

2.  **SSHで接続し、シスチE��を更新する**
    - PCからSSHでRaspberry Piに接続します、E
    - `sudo apt update && sudo apt full-upgrade -y` を実行して、シスチE��を最新の状態にします、E

3.  **BCNOFNeシスチE��をインスト�Eルする**
    - こ�Eガイド�E **[第3部: BCNOFNeの進水](#第3部-bcnofneの進水---aiシスチE��のインスト�Eル)** に戻り、スチE��チEから頁E��に実行してください、E


## 🧭 これからの航海

あなた�EBCNOFNeシスチE��は、今、E��かに自律航行を開始しました、E

- **日常の運用**: **[📄 USER_MANUAL.md](./USER_MANUAL.md)** を読んで、AIとの対話方法やシスチE��の管琁E��法を学びましょぁE��E
- **LINEやDiscordで通知**を受け取ったり、指示を�Eしたりできます、E
- **自己進匁E*: AIは自ら�Eコードを改喁E��、日、E��くなってぁE��ます、E

**ようこそ、BCNOFNeの船長。あなた�E素晴らしぁE��海が、今ここから始まります！E*
