# OLED・ファン制御シスチE��設計書

---

## 1. 概要E

Raspberry Pi 4B用Mini Towerクーラーに付属するOLEDチE��スプレイとPWMファンを制御し、シスチE��状態とAI状態をリアルタイム表示するシスチE��を設計します、E

---

## 2. ハ�Eドウェア仕槁E

### 2.1 OLEDチE��スプレイ

一般皁E��Raspberry Pi用Mini TowerクーラーのOLEDは以下�E仕様です、E

| 頁E�� | 仕槁E|
| :--- | :--- |
| **チE��スプレイ** | SSD1306 128x64ピクセル OLED |
| **インターフェース** | I2C |
| **I2Cアドレス** | 0x3C�E�標準！E|
| **行数** | 4行！Ex8フォント使用時！E|
| **斁E��数/衁E* | 紁E1斁E��！Ex8フォント使用時！E|

### 2.2 PWMファン

| 頁E�� | 仕槁E|
| :--- | :--- |
| **制御方弁E* | PWM�E�Eulse Width Modulation�E�E|
| **GPIO端孁E* | GPIO 18�E�EWM0�E�E|
| **周波数** | 25kHz�E�標準！E|
| **チE��ーチE��サイクル** | 0%�E�停止�E�、E00%�E�最大�E�E|

---

## 3. OLED表示仕槁E

### 3.1 表示レイアウチE

```
┌──────────────────────━E
━ECPU:55°C  Load:45%   ━E ↁE1行目�E�CPU温度 + CPU使用玁E
━EMem:60%  SSD:75%     ━E ↁE2行目�E�メモリ使用玁E+ SSD使用玁E
━EFan:2500RPM          ━E ↁE3行目�E�ファン状慁E
━EAI:Acting            ━E ↁE4行目�E�AI状慁E
└──────────────────────━E
```

### 3.2 AI状態表示

| 状慁E| 表示 | 説昁E|
| :--- | :--- | :--- |
| **Idle** | `AI:Idle` | アイドル状慁E|
| **Planning** | `AI:Planning` | タスク計画中 |
| **Acting** | `AI:Acting` | コマンド実行中 |
| **Moving Files** | `AI:Moving Files` | ファイル移動中 |
| **Error** | `AI:Error` | エラー発甁E|
| **Waiting Approval** | `AI:Wait Approval` | 課金承認征E�� |

---

## 4. ファン制御仕槁E

### 4.1 温度連動制御

| CPU温度 | ファン速度 | PWMチE��ーチE��サイクル | 説昁E|
| :--- | :--- | :--- | :--- |
| **、E0°C** | 停止/低送E| 0%、E0% | 静音優允E|
| **50、E0°C** | 中送E| 50% | バランス |
| **60、E0°C** | 高送E| 75% | 冷却優允E|
| **70°C、E* | 最大 | 100% | 緊急冷却 + 警告通知 |

### 4.2 警告通知

CPU温度ぁE0°C以上になった場合、以下�E通知を送信します、E

- **Discord**: 緊急通知
- **LINE**: 緊急通知
- **ログ**: ERROR レベルで記録

---

## 5. AI状態監要E

### 5.1 状態ファイル

AIエージェント�E、以下�Eファイルに状態を出力します、E

**ファイルパス**: `/var/run/ai_state.json`

**フォーマッチE*:
```json
{
  "state": "Acting",
  "task": "NAS file migration",
  "timestamp": "2026-02-19 12:34:56"
}
```

### 5.2 状態�E種顁E

- `Idle`: アイドル状慁E
- `Planning`: タスク計画中
- `Acting`: コマンド実行中
- `Moving Files`: ファイル移動中
- `Error`: エラー発甁E
- `Waiting Approval`: 課金承認征E��

---

## 6. シスチE��アーキチE��チャ

```
┌─────────────────────────────────────────━E
━E        Raspberry Pi 4B                 ━E
━E                                        ━E
━E ┌────────────────━E ┌───────────────━E━E
━E ━EAIエージェンチE ━E ━EシスチE��監要E ━E━E
━E ━E(agent_core.py)━E ━E(psutil)      ━E━E
━E └────────┬───────━E └───────┬───────━E━E
━E          ━E                 ━E        ━E
━E          ━E状態�E劁E        ━E惁E��取得│
━E          ↁE                 ↁE        ━E
━E ┌────────────────────────────────────━E━E
━E ━E  OLED・ファン制御モジュール       ━E━E
━E ━E  (oled_fan_controller.py)        ━E━E
━E ├────────────────────────────────────┤ ━E
━E ━E• AI状態読み込み                   ━E━E
━E ━E• シスチE��惁E��取征E                ━E━E
━E ━E• OLED表示更新                     ━E━E
━E ━E• PWMファン制御                    ━E━E
━E ━E• 温度監視�E警呁E                  ━E━E
━E └─────────┬──────────────────┬───────━E━E
━E           ━E                 ━E        ━E
━E           ↁE                 ↁE        ━E
━E ┌─────────────────━E ┌──────────────━E━E
━E ━EOLED (I2C)      ━E ━EPWMファン     ━E━E
━E ━ESSD1306         ━E ━E(GPIO 18)    ━E━E
━E └─────────────────━E └──────────────━E━E
└─────────────────────────────────────────━E
```

---

## 7. 忁E��なライブラリ

### 7.1 Python パッケージ

| パッケージ | 用送E|
| :--- | :--- |
| **Adafruit-SSD1306** | OLEDチE��スプレイ制御 |
| **Pillow (PIL)** | 画像�EチE��スト描画 |
| **RPi.GPIO** | GPIO制御 |
| **psutil** | シスチE��惁E��取征E|
| **smbus2** | I2C通信 |

### 7.2 シスチE��パッケージ

```bash
sudo apt-get install -y python3-dev python3-pip i2c-tools
```

---

## 8. GPIO・I2C設宁E

### 8.1 I2C有効匁E

```bash
sudo raspi-config
# Interface Options ↁEI2C ↁEEnable
```

また�E、`/boot/config.txt` に追訁E

```
dtparam=i2c_arm=on
```

### 8.2 PWM設宁E

GPIO 18をPWM0として使用します。`/boot/config.txt` に追訁E

```
dtoverlay=pwm,pin=18,func=2
```

---

## 9. 低負荷設訁E

### 9.1 更新頻度

- **OLED更新**: 2秒ごと
- **ファン制御**: 5秒ごと
- **AI状態チェチE��**: 1秒ごと

### 9.2 CPU使用玁E

目樁E **1%以丁E*

---

## 10. セキュリチE��

### 10.1 ファイルパ�Eミッション

```bash
# AI状態ファイル
sudo touch /var/run/ai_state.json
sudo chmod 666 /var/run/ai_state.json
```

### 10.2 GPIO アクセス

ユーザーめE`gpio` グループに追加:

```bash
sudo usermod -a -G gpio,i2c pi
```

---

**こ�E設計に基づぁE��、実裁E��進めます、E*
