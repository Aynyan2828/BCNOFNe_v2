# shipOS 音声サブシスチE�� インスト�EルガイチE
> Raspberry Pi 4B / オフライン優先で動作する音声会話・通知・独り言

---

## 1. シスチE��依存パチE��ージ

```bash
sudo apt update && sudo apt install -y \
  build-essential cmake git \
  python3-pip python3-venv \
  evtest \
  alsa-utils pulseaudio pipewire wireplumber \
  libsndfile1-dev
```

---

## 2. whisper.cpp�E�オフラインSTT�E�E

```bash
cd /home/pi
git clone https://github.com/ggerganov/whisper.cpp.git
cd whisper.cpp

# cmakeビルチE
cmake -B build
cmake --build build -j4

# tinyモチE���E�軽量�EPi4推奨�E�E
bash models/download-ggml-model.sh tiny

# 動作テスチE
./build/bin/whisper-cli -m models/ggml-tiny.bin -f samples/jfk.wav -l ja --no-timestamps
```

> baseモチE��を使ぁE��吁E `bash models/download-ggml-model.sh base`
> config.yaml の `stt.whisper_cpp.model` を変更

---

## 3. OpenAI TTS�E�音声合�E�E�E

> Piperには公式�E日本語音声モチE��が存在しなぁE��め、OpenAI TTS APIを使用

```bash
# openaiパッケージインスト�Eル
pip install openai

# .envにAPIキーを設宁E
echo 'OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx' >> /home/pi/BCNOFNe_v2/.env

# 動作テスチE
python3 -c "
import openai, os
client = openai.OpenAI()
response = client.audio.speech.create(
    model='tts-1', voice='nova', input='チE��ト音声です。shipOS起動完亁E,
    response_format='wav'
)
response.stream_to_file('/tmp/test_tts.wav')
print('OK: /tmp/test_tts.wav')
"
aplay /tmp/test_tts.wav
```

---

## 4. Python依孁E

```bash
cd /home/pi/BCNOFNe_v2
pip install evdev pyyaml psutil openai
```

---

## 5. 入力デバイス確誁E

```bash
# マクロパッド�EチE��イス番号を確誁E
sudo evtest
# ↁE/dev/input/event12 等を確誁E

# キーコード確誁E
sudo evtest /dev/input/event12
# F13=183, F14=184, F15=185, F16=186, F17=187
# VolumeUp=115, VolumeDown=114

# 安定パス確認（推奨�E�E
ls -la /dev/input/by-id/
```

---

## 6. 権限設宁E

```bash
# piユーザーをinput/audioグループに追加
sudo usermod -aG input,audio pi

# 再起動して反映
sudo reboot
```

---

## 7. オーチE��オ確誁E

```bash
# 出力デバイス確誁E
aplay -l

# 入力デバイス確誁E
arecord -l

# スピ�EカーチE��チE
speaker-test -t wav -c 2

# 録音→�E生テスチE
arecord -D default -f S16_LE -r 16000 -c 1 -d 5 /tmp/test.wav
aplay /tmp/test.wav
```

---

## 8. 設定カスタマイズ

`src/audio/config.yaml` を環墁E��合わせて編雁E

```yaml
input:
  device_path: "/dev/input/event12"  # evtestで確認した番号

stt:
  engine: "whisper_cpp"
  whisper_cpp:
    binary: "/home/pi/whisper.cpp/build/bin/whisper-cli"
    model: "/home/pi/whisper.cpp/models/ggml-tiny.bin"

tts:
  engine: "openai_tts"
  openai_tts:
    model: "tts-1"      # tts-1 or tts-1-hd
    voice: "nova"       # alloy, echo, fable, onyx, nova, shimmer
```

---

## 9. systemd設宁E

```bash
# サービスファイルコピ�E
sudo cp /home/pi/BCNOFNe_v2/systemd/shipos-audio.service /etc/systemd/system/

# 有効匁E
sudo systemctl daemon-reload
sudo systemctl enable shipos-audio.service
sudo systemctl start shipos-audio.service

# スチE�Eタス確誁E
sudo systemctl status shipos-audio.service

# ログ確誁E
journalctl -u shipos-audio -f
```

---

## 10. 動作確認チェチE��リスチE

| チE��チE| 操佁E| 期征E��果 |
|--------|------|----------|
| F13 会話 | 押して話す�E離ぁE| 音声認識�E応答�E甁E|
| F14 ミューチE| 押ぁE| 「独り言ミュートしたよ、E|
| F15 状慁E| 押ぁE| CPU温度等を読み上げ |
| F16 航海日誁E| 押ぁE| 日誌記録�E�読み上げ |
| F17 緊急停止 | 押ぁE| 「緊急停止するね」�EAI停止 |
| ノブ | 回す | 音量変化 |
| 独り言 | 7-25刁E��E�� | 小音量で独り言 |

---

## 11. トラブルシューチE

**チE��イス番号が変わめE**
ↁE`/dev/input/by-id/` のシンボリチE��リンクを使用

**権限エラー (Permission denied):**
ↁE`sudo usermod -aG input pi && sudo reboot`

**PipeWire/ALSA刁E��替ぁE**
ↁE`wpctl status` で確認、`wpctl set-volume` で音量制御

**無音:**
ↁE`aplay -l` で出力�E確認、`wpctl set-default` でシンク設宁E

**whisper.cppが遅ぁE**
ↁEtinyモチE��に変更、スレチE��数を調整 (`threads: 2`)

**Piperエラー:**
ↁEモチE��ファイルの存在確認、`chmod +x /home/pi/piper/piper`

---

## 12. CPU負荷対筁E

- whisper.cppはtinyモチE��推奨�E�Easeより2倍速い�E�E
- Piperは軽量！E00ms以冁E��合�E�E�E
- 独り言間隔を庁E��る！Eonfig.yamlの `monologue.min_interval_min`�E�E
- 録音は16kHz mono�E�最小帯域！E
