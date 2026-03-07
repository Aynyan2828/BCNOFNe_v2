# OLED・ファン制御シスチE��

---

## 概要E

Raspberry Pi 4B用Mini Towerクーラーに付属するOLEDチE��スプレイとPWMファンを制御し、シスチE��状態とAI状態をリアルタイム表示するシスチE��です、E

---

## 主な機�E

### 📺 OLED表示

4行�Eリアルタイム表示:
1.  **1行目**: CPU温度 + CPU使用玁E
2.  **2行目**: メモリ使用玁E+ SSD使用玁E
3.  **3行目**: ファン状態！EPMまた�EスチE�Eタス�E�E
4.  **4行目**: AI状態！Edle / Planning / Acting / Moving Files / Error / Wait Approval�E�E

### 🌡 温度連動ファン制御

| CPU温度 | ファン速度 | PWMチE��ーチE�� |
| :--- | :--- | :--- |
| 、E0°C | 停止/低送E| 0%、E0% |
| 50、E0°C | 中送E| 50% |
| 60、E0°C | 高送E| 75% |
| 70°C、E| 最大 + 警呁E| 100% |

### 🚨 高温警呁E

CPU温度ぁE0°C以上になると、Discord/LINEに緊急通知を送信します、E

---

## ファイル構�E

```
hardware/
├── README_HARDWARE.md              # こ�Eファイル
├── HARDWARE_DESIGN.md              # 設計書
├── INSTALL_GUIDE_HARDWARE.md       # インスト�EルガイチE
├── requirements.txt                # Pythonパッケージ一覧
├── fan_controller.py               # PWMファン制御モジュール
├── oled_display.py                 # OLED表示モジュール
└── oled_fan_controller.py          # 統合制御モジュール
```

---

## クイチE��スターチE

### 1. インスト�Eル

詳細は **INSTALL_GUIDE_HARDWARE.md** を参照してください、E

```bash
# I2CとPWMを有効匁E
sudo raspi-config

# ライブラリをインスト�Eル
cd /home/pi/BCNOFNe_v2/hardware
pip3 install -r requirements.txt

# systemdサービスを登録
sudo cp ../systemd/oled-fan-controller.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable oled-fan-controller.service
sudo systemctl start oled-fan-controller.service
```

### 2. 動作確誁E

```bash
# サービスの状態を確誁E
sudo systemctl status oled-fan-controller.service

# ログを確誁E
journalctl -u oled-fan-controller.service -f
```

---

## 技術仕槁E

### ハ�Eドウェア

| 頁E�� | 仕槁E|
| :--- | :--- |
| **OLED** | SSD1306 128x64ピクセル (I2C, 0x3C) |
| **ファン** | PWM制御 (GPIO 18, 25kHz) |

### ソフトウェア

| 頁E�� | 仕槁E|
| :--- | :--- |
| **OLED更新頻度** | 2秒ごと |
| **ファン制御頻度** | 5秒ごと |
| **AI状態チェチE��** | 1秒ごと |
| **CPU使用玁E��樁E* | 1%以丁E|

---

## トラブルシューチE��ング

### OLEDが表示されなぁE

```bash
# I2C接続を確誁E
i2cdetect -y 1
```

- `3c` が表示されてぁE��ば、OLEDは認識されてぁE��す、E

### ファンが回転しなぁE

- GPIO 18の接続を確認してください、E
- `/boot/config.txt` に `dtoverlay=pwm,pin=18,func=2` が追加されてぁE��か確認してください、E

### ログの確誁E

```bash
journalctl -u oled-fan-controller.service -n 50
```

---

**詳細は吁E��キュメントを参�Eしてください、E*
