# Raspberry Pi 完�EセチE��アチE�EガイチE- BCNOFNeシスチE��への第一歩

---

## 🚀 はじめに

こ�Eガイド�E、E*BCNOFNe�E��Eクノフネ）シスチE��**を動かすための母艦となめE**Raspberry Pi�E�ラズベリーパイ�E�E* の準備を、ゼロから完璧にサポ�Eトするため�Eも�Eです、E

パソコンに詳しくなぁE��でも、この手頁E��りに進めれば、AIサーバ�Eの土台を確実に構築できます。専門用語�E都度解説するので、安忁E��て進めてください、E

### こ�Eガイドで達�Eできること

1. ✁ERaspberry PiのOSをインスト�Eルできる
2. ✁ERaspberry Piの初期設定を完亁E��きる
3. ✁E**SSH**とぁE��遠隔操作方法を有効にできる
4. ✁E自宁E�EネットワークにRaspberry Piを接続できる

---

## 1. 準備するも�EリスチE

まず�E、忁E��なハ�Eドウェアを揃えましょぁE��E

| 忁E��アイチE�� | 説昁E| 備老E|
| :--- | :--- | :--- |
| **Raspberry Pi 4 Model B** | AIシスチE��の頭脳、E*メモリ4GB以丁E*を強く推奨します、E| 8GB版が琁E��皁E��す、E|
| **microSDカーチE* | OSをインスト�Eルする記�E媒体、E*32GB以丁E*、E*Class 10 / U1**以上を推奨、E| 高速なも�Eほど快適です、E|
| **電源アダプター** | Raspberry Pi 4B専用の **USB Type-C、EV/3.0A** のも�E、E| 電圧不足は動作不安定�E原因になります、E|
| **PC�E�Eindows, Mac, Linux�E�E* | microSDカードにOSを書き込むために使ぁE��す、E| microSDカードリーダーも忁E��です、E|
| **Mini Tower Kit** | �E�推奨�E�CPUを�E却し、状態を表示するOLEDが付いたケース、E| 今回のシスチE��に最適化されてぁE��す、E|

| あると便利なアイチE�� | 説昁E|
| :--- | :--- |
| **モニター** | 初回設定時に画面を確認するために使ぁE��す、E| microHDMIケーブルが忁E��です、E|
| **USBキーボ�Eド�Eマウス** | 初回設定時に操作するために使ぁE��す、E|

**💡 ポインチE*
初回設定さえ終われ�E、モニターめE��ーボ�Eド�E不要になります。その後�E、お使ぁE�EPCからすべての操作が可能です、E

---

## 2. OSのインスト�Eル - Raspberry Pi Imagerを使おう

Raspberry Piの頭脳となるOS�E�基本ソフト�E�をmicroSDカードにインスト�Eルします、E

### スチE��チE: Raspberry Pi ImagerをダウンローチE

1.  お使ぁE�EPCで、[Raspberry Pi公式サイチE(https://www.raspberrypi.com/software/)にアクセスします、E
2.  お使ぁE�EOS�E�Eindows, macOS, Ubuntu�E�に合った「Raspberry Pi Imager」をダウンロードし、インスト�Eルします、E

### スチE��チE: OSをmicroSDカードに書き込む

1.  PCにmicroSDカードを接続します、E
2.  Raspberry Pi Imagerを起動します、E

3.  **「OSを選ぶ、E* をクリチE��し、以下�E頁E��選択します、E
    - `Raspberry Pi OS (other)` ↁE`Raspberry Pi OS (Legacy, 64-bit) Lite`
    - **Lite牁E*は画面表示がシンプルな刁E��AIサーバ�Eとしての動作が軽快になります、E

4.  **「ストレージを選ぶ、E* をクリチE��し、接続したmicroSDカードを選択します、E

5.  **歯車アイコン�E�詳細設定！E* をクリチE��します、E*ここが最重要です！E*

    - **ホスト名を設定すめE*: `raspberrypi.local` のままでOKです、E
    - **SSHを有効化すめE*: ✁E**忁E��チェチE��を�Eれてください、E*
        - `パスワード認証を使ぁE を選択します、E
    - **ユーザー名とパスワードを設定すめE*: 
        - **ユーザー吁E*: `pi` �E�また�E好きな名前�E�E
        - **パスワーチE*: **絶対に忘れなぁE��かつ推測されにくいも�E**を設定してください、E
    - **Wi-Fiを設定すめE*: ✁E**チェチE��を�Eれます、E*
        - **SSID**: あなた�E家のWi-Fiネットワーク吁E
        - **パスワーチE*: Wi-FiのパスワーチE
        - **Wi-Fiを使ぁE��**: `JP` (Japan)
    - **ロケール設定をする**: 
        - **タイムゾーン**: `Asia/Tokyo`
        - **キーボ�EドレイアウチE*: `jp`

6.  設定が終わったら **「保存、E* をクリチE��します、E

7.  **「書き込む、E* をクリチE��します。確認メチE��ージが�Eたら「�EぁE��を選択します、E
    - microSDカード�E中身はすべて消去されます、E

8.  書き込みが完亁E��るまで数刁E��E��ます。「書き込みが完亁E��ました」と表示されたら成功です！E

---

## 3. Raspberry Piの起動と初回設宁E

1.  PCからmicroSDカードを取り出し、Raspberry Pi本体�EカードスロチE��に挿入します、E
2.  �E�推奨�E�Mini Tower KitなどのケースにRaspberry Piを絁E��込みます、E
3.  電源アダプターを接続すると、�E動的にRaspberry Piが起動します、E
    - 基板上�ELEDが点滁E��始めます、E

4.  **初回起動時は、E刁E��ど征E��ましょぁE��E*
    - こ�E間に、シスチE��が�E動で初期設定を行い、Wi-Fiに接続します、E

---

## 4. SSHとは�E�E- 未来の扉を開く鍵

**SSH (Secure Shell)** とは、一言でぁE��と、E*ネットワーク経由で他�Eコンピュータを安�Eに遠隔操作するため�E仕絁E��**」です、E

![SSHのイメージ](https://i.imgur.com/xG4f4hS.png)

これを使ぁE��とで、あなた�E自刁E�EPCから、Raspberry Piの中に入り込んでコマンドを実行できます。まるで魔法�Eようです、E

### なぜSSHが忁E��なの�E�E

- **モニターめE��ーボ�Eドが不要になめE*: 一度設定すれ�E、Raspberry Piは家のどこかに置ぁE��おくだけでOK、E
- **コマンド�Eコピ�E�E�E�Eーストが楽**: PCでコピ�Eしたコマンドを、そのままRaspberry Pi上で実行できます、E
- **効玁E��な作業**: これからのインスト�Eル作業は、すべてSSH経由で行います、E

OSのインスト�Eル時にSSHを有効にしたので、あなた�ERaspberry Piはすでに遠隔操作を受け付ける準備ができてぁE��す、E

---

## ✁E次のスチE��チE

お疲れ様でした�E�これでBCNOFNeシスチE��の母艦となるRaspberry Piの準備が整ぁE��した、E

次のガイドでは、いよいよあなた�EPCからRaspberry PiにSSHで接続し、IPアドレスの謎を解き�EかしてぁE��ます、E

➡�E�E**[SSH接続とIPアドレス確認�E詳細ガイド](./SSH_IP_GUIDE.md)へ進む**
