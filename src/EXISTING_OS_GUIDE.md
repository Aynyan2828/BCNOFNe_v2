# 既存�ERaspberry Pi OSへのSSH有効化！E��加インスト�EルガイチE

---

## 🚀 はじめに

「すでにRaspberry Piを使ってぁE��、OSもインスト�Eル済みだけど、BCNOFNeシスチE��を追加したぁE��、E

こ�Eガイド�E、そんなあなた�Eために作られました、E

新品�EmicroSDカードから始める�Eではなく、E*現在お使ぁE�E環墁E��、後からSSHを有効化し、BCNOFNeシスチE��を安�Eに追加インスト�Eルする**方法を解説します、E

### こ�Eガイドでできること

1. ✁E**モニターとキーボ�Eドを使ってSSHを有効匁E*する方法がわかめE
2. ✁E**PCだけでSSHを有効化（�EチE��レス設定！E*する方法がわかめE
3. ✁E既存�E環墁E��BCNOFNeシスチE��をインスト�Eルする手頁E��わかめE

---

## 1. SSHを有効化すめE- 2つの方況E

SSH�E�遠隔操作）が有効になってぁE��ぁE��、PCからRaspberry Piを操作できません。お使ぁE�E状況に合わせて、どちらかの方法でSSHを有効にしてください、E

### 方法A: モニターとキーボ�Eドがある場合（一番簡単！E

Raspberry Piにモニター、キーボ�Eド、�Eウスを接続して直接操作できる方向けです、E

1.  **Raspberry Piを起勁E*し、デスクトップ画面また�Eコマンドラインを開きます、E

2.  **ターミナルを開きます、E*
    - チE��クトップ画面の場吁E 画面左上�E黒いターミナルアイコンをクリチE��します、E

3.  以下�Eコマンドを入力して、Raspberry Piの設定ツールを起動します、E

    ```bash
    sudo raspi-config
    ```

4.  青い設定画面が表示されます。キーボ�Eド�E矢印キーで操作します、E
    - `3 Interface Options` を選択してEnterキーを押します、E

    ![raspi-config main menu](https://i.imgur.com/3ZJzQ3m.png)

5.  次に、`I2 SSH` を選択してEnterキーを押します、E

    ![raspi-config interface options](https://i.imgur.com/s4pB1a7.png)

6.  「Would you like the SSH server to be enabled?」とぁE��質問が表示されたら、`<Yes>` を選択してEnterキーを押します、E

    ![Enable SSH confirmation](https://i.imgur.com/J8b3hRA.png)

7.  「The SSH server is enabled」と表示されたら成功です。`<Ok>` を選択してEnterキーを押します、E

8.  允E�E画面に戻ったら、`Finish` を選択して設定ツールを終亁E��ます。�E起動を求められたら `<Yes>` を選択してください、E

これで、あなた�ERaspberry PiでSSHが有効になりました�E�E

### 方法B: PCしかなぁE��合（�EチE��レス設定！E

モニターめE��ーボ�Eドが手�Eになく、PCだけで設定を完結させたぁE��向けです、E

1.  **Raspberry Piの電源を刁E��**、microSDカードを取り出します、E

2.  PCにmicroSDカードを接続します、E

3.  エクスプローラー�E�Eindows�E�また�EFinder�E�Eac�E�で、microSDカード�E中身を表示します、E
    - `boot` とぁE��名前のドライブ（パーチE��ション�E�が見える�Eずです、E

4.  **`boot` ドライブ�E直下に、`ssh` とぁE��名前の空のファイルを作�Eします、E*

    - **重要E*: ファイル名�E `ssh` だけで、拡張子！E.txt`など�E��E付けなぁE��ください、E

    #### Windowsでの作�E方況E
    1. `boot` ドライブ�Eで右クリチE�� ↁE`新規作�E` ↁE`チE��スチEドキュメンチE を選択、E
    2. `新しいチE��スチEドキュメンチEtxt` とぁE��ファイルができるので、名前を `ssh` に変更します、E
    3. 「拡張子を変更すると、ファイルが使えなくなる可能性があります。」と警告が出たら、「�EぁE��を選択します、E
       - **もし拡張孁E`.txt` が見えなぁE��吁E*: エクスプローラーの `表示` タチEↁE`ファイル名拡張子` にチェチE��を�Eれてください、E

    #### Macでの作�E方況E
    1. ターミナルを起動します、E
    2. 以下�Eコマンドを実行します。！EBOOTNAME` は実際の`boot`ドライブ�E名前に置き換えてください�E�E
       ```bash
       touch /Volumes/BOOTNAME/ssh
       ```

5.  ファイルが作�Eできたら、PCからmicroSDカードを安�Eに取り出します、E

6.  Raspberry PiにmicroSDカードを戻し、E��源を入れます、E

Raspberry Piは起動時に `ssh` ファイルの存在を検知し、E*自動的にSSHを有効にしてから、そのファイルを削除します、E* これで、SSHが有効になりました、E

---

## 2. 既存環墁E��のインスト�Eル手頁E

SSHを有効にしたら、いよいめECNOFNeシスチE��をインスト�Eルします、E

### スチE��チE: SSHで接続すめE

まず、Raspberry PiのIPアドレスを特定し、PCからSSHで接続します、E

> こ�E手頁E��わからなぁE��合�E、E*[📄 SSH接続とIPアドレスの謎](./SSH_IP_GUIDE.md)** を参照してください、E

```bash
# ユーザー名�EチE��ォルトだと `pi` でぁE
ssh pi@<あなた�ERaspberryPiのIPアドレス>
```

### スチE��チE: シスチE��の更新

まず、既存�EシスチE��を最新の状態にします。これにより、後�Eインスト�Eルがスムーズに進みます、E

```bash
sudo apt update && sudo apt full-upgrade -y
```

### スチE��チE: BCNOFNeシスチE��のインスト�Eル

ここから先�E、基本皁E�� **[📄 INSTALL_GUIDE_ULTIMATE.md](./INSTALL_GUIDE_ULTIMATE.md)** の **「第3部: BCNOFNeの進水、E* と同じ手頁E��す、E

1.  **ファイルのダウンロードと展開**
    - `git` めE`unzip` が既にあれば、インスト�Eルのコマンド�E不要です、E
    - `scp` などで `BCNOFNe_v2_ultimate.zip` を転送し、展開します、E

2.  **忁E��なソフトウェアのインスト�Eル**
    - `pip3 install -r requirements.txt` などを実行します、E
    - 既存�E環墁E��よっては、すでにインスト�Eル済みのパッケージがあるかもしれませんが、問題ありません、E

3.  **環墁E��数の設宁E*
    - `.env` ファイルを作�Eし、APIキーなどを設定します、E

4.  **ハ�Eドウェア設宁E*
    - `sudo raspi-config` でI2Cなどを有効化します、E

5.  **自動起動サービスの設宁E*
    - systemdサービスファイルをコピ�Eし、有効化します、E

6.  **Tailscaleのインスト�Eル**
    - インスト�Eルスクリプトを実行します、E

### スチE��チE: 再起動と動作確誁E

すべての手頁E��完亁E��たら、Raspberry Piを�E起動します、E

```bash
sudo reboot
```

再起動後、`systemctl status` コマンドで吁E��ービスが正常に動作してぁE��か確認してください、E

---

## 💡 注意点

- **ポ�Eト�E競吁E*: もし既存�E環墁E��Webサーバ�E�E��EーチE0, 443�E�や他�Eサービスが動ぁE��ぁE��場合、BCNOFNeシスチE��の機�Eと競合する可能性があります。その場合�E、設定ファイルを調整する忁E��があります、E
- **リソース消費**: BCNOFNeシスチE��は、特にAIが活発に動作してぁE��ときにCPUめE��モリを消費します。既存�Eアプリケーションと同時に動かす場合�E、リソースの監視を推奨します！ELED表示機�Eが役立ちます）、E

これで、あなた�E既存�ERaspberry Pi環墁E��、強力なAIアシスタントを搭載した究極のサーバ�Eに生まれ変わりました�E�E
