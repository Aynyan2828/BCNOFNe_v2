# 繝帙ャ繝医ヵ繧｣繝・け繧ｹ v2.1

## 譖ｴ譁ｰ譌･: 2026蟷ｴ2譛・3譌･

## 菫ｮ豁｣蜀・ｮｹ

### 蝠城｡・ 繧ｷ繧ｹ繝・Β襍ｷ蜍暮夂衍縺ｨ螳溯｡後Ο繧ｰ#1縺檎┌髯舌Ν繝ｼ繝励〒騾∽ｿ｡縺輔ｌ繧・

**逞・憾**:
- Discord縺ｫ縲後す繧ｹ繝・Β襍ｷ蜍輔阪→縲悟ｮ溯｡後Ο繧ｰ #1縲阪′蟒ｶ縲・→騾∽ｿ｡縺輔ｌ繧・
- LINE縺ｫ繧ょ酔讒倥・騾夂衍縺檎ｹｰ繧願ｿ斐＠騾∽ｿ｡縺輔ｌ繧・

**蜴溷屏**:

1. **line_bot.py縺ｮ繝・せ繝医さ繝ｼ繝峨′螳溯｡後＆繧後※縺・◆**
   - systemd繧ｵ繝ｼ繝薙せ縺ｧ`python3 line_bot.py`繧貞ｮ溯｡後☆繧九→縲～if __name__ == "__main__"`繝悶Ο繝・け縺悟ｮ溯｡後＆繧後ｋ
   - 縺薙・繝悶Ο繝・け縺ｧ襍ｷ蜍暮夂衍縺ｨ螳溯｡後Ο繧ｰ#1繧帝∽ｿ｡縺励※縺九ｉ邨ゆｺ・
   - systemd縺ｮ`Restart=always`險ｭ螳壹↓繧医ｊ縲∫ｵゆｺ・ｾ後☆縺舌↓蜀崎ｵｷ蜍・
   - 邨先棡縺ｨ縺励※辟｡髯舌Ν繝ｼ繝励′逋ｺ逕・

2. **check_line_commands縺碁㍾隍・他縺ｳ蜃ｺ縺励＆繧後※縺・◆**
   - `run_iteration_with_monitoring`蜀・ｼ・59陦檎岼・・
   - `run`繝｡繧ｽ繝・ラ蜀・ｼ・96陦檎岼・・
   - 荳｡譁ｹ縺ｧ蜻ｼ縺ｳ蜃ｺ縺輔ｌ縺ｦ縺・◆縺溘ａ縲・㍾隍・メ繧ｧ繝・け縺檎匱逕・

3. **襍ｷ蜍暮夂衍縺ｮ驥崎､・亟豁｢讖溯・縺後↑縺九▲縺・*
   - systemd繧ｵ繝ｼ繝薙せ縺悟・襍ｷ蜍輔＆繧後ｋ縺溘・縺ｫ襍ｷ蜍暮夂衍縺碁∽ｿ｡縺輔ｌ繧・
   - 遏ｭ譎る俣縺ｫ隍・焚蝗櫁ｵｷ蜍暮夂衍縺碁∽ｿ｡縺輔ｌ繧句庄閭ｽ諤ｧ

**菫ｮ豁｣蜀・ｮｹ**:

### 1. line_bot.py縺ｮ繝・せ繝医さ繝ｼ繝峨ｒWebhook繧ｵ繝ｼ繝舌・襍ｷ蜍輔↓螟画峩

**菫ｮ豁｣蜑・*:
```python
# 繝・せ繝育畑
if __name__ == "__main__":
    bot = LINEBot()
    
    # 繝・せ繝磯∽ｿ｡
    print("襍ｷ蜍暮夂衍繧帝∽ｿ｡...")
    bot.send_startup_notification()
    
    print("螳溯｡後Ο繧ｰ繧帝∽ｿ｡...")
    bot.send_execution_log(
        iteration=1,
        goal="繧ｷ繧ｹ繝・Β縺ｮ迥ｶ諷狗｢ｺ隱・,
        commands=["ls -la", "df -h"],
        results=[{"success": True}, {"success": True}]
    )
    
    print("繝・せ繝亥ｮ御ｺ・)
```

**菫ｮ豁｣蠕・*:
```python
# Webhook繧ｵ繝ｼ繝舌・襍ｷ蜍・
if __name__ == "__main__":
    print("LINE Bot Webhook繧ｵ繝ｼ繝舌・繧定ｵｷ蜍輔＠縺ｾ縺・..")
    print("繝昴・繝・ 5000")
    print("Ctrl+C縺ｧ蛛懈ｭ｢")
    
    # 迺ｰ蠅・､画焚縺九ｉ隱崎ｨｼ諠・ｱ繧貞叙蠕・
    bot = LINEBot()
    
    # Webhook繧ｵ繝ｼ繝舌・襍ｷ蜍・
    bot.run_webhook_server(host="0.0.0.0", port=5000)
```

**螟画峩繝輔ぃ繧､繝ｫ**: `src/line_bot.py`

### 2. check_line_commands縺ｮ驥崎､・他縺ｳ蜃ｺ縺励ｒ蜑企勁

**菫ｮ豁｣蜑・*:
```python
while self.running:
    try:
        # LINE繧ｳ繝槭Φ繝峨メ繧ｧ繝・け
        self.check_line_commands()
        
        # 繧､繝・Ξ繝ｼ繧ｷ繝ｧ繝ｳ螳溯｡・
        self.run_iteration_with_monitoring()
```

**菫ｮ豁｣蠕・*:
```python
while self.running:
    try:
        # 繧､繝・Ξ繝ｼ繧ｷ繝ｧ繝ｳ螳溯｡鯉ｼ・INE繧ｳ繝槭Φ繝峨メ繧ｧ繝・け繧ょ性繧・・
        self.run_iteration_with_monitoring()
```

**螟画峩繝輔ぃ繧､繝ｫ**: `src/main.py`

### 3. 襍ｷ蜍暮夂衍縺ｮ驥崎､・亟豁｢讖溯・繧定ｿｽ蜉

**譁ｰ隕上ヵ繧｡繧､繝ｫ**: `src/startup_flag.py`

襍ｷ蜍輔ヵ繝ｩ繧ｰ繧堤ｮ｡逅・☆繧九け繝ｩ繧ｹ繧定ｿｽ蜉・・
- 譛蠕後・襍ｷ蜍暮夂衍騾∽ｿ｡譎ょ綾繧定ｨ倬鹸
- 5蛻・ｻ･蜀・↓蜀榊ｺｦ襍ｷ蜍暮夂衍縺碁∽ｿ｡縺輔ｌ縺ｪ縺・ｈ縺・↓縺吶ｋ
- systemd繧ｵ繝ｼ繝薙せ縺ｮ蜀崎ｵｷ蜍墓凾縺ｫ繧る㍾隍・夂衍繧帝亟豁｢

**螟画峩繝輔ぃ繧､繝ｫ**: `src/main.py`

```python
def send_startup_notifications(self):
    """襍ｷ蜍暮夂衍繧帝∽ｿ｡・磯㍾隍・亟豁｢莉倥″・・""
    # 襍ｷ蜍輔ヵ繝ｩ繧ｰ繝√ぉ繝・け
    startup_flag = StartupFlag("/home/pi/BCNOFNe_v2/.startup_flag")
    
    if not startup_flag.should_send_startup_notification(cooldown_minutes=5):
        print("襍ｷ蜍暮夂衍縺ｯ譛霑・蛻・ｻ･蜀・↓騾∽ｿ｡貂医∩縺ｧ縺吶ゅせ繧ｭ繝・・縺励∪縺吶・)
        return
    
    print("襍ｷ蜍暮夂衍繧帝∽ｿ｡荳ｭ...")
    
    # Discord騾夂衍
    self.discord.send_startup_notification()
    
    # LINE騾夂衍
    self.line.send_startup_notification()
    
    # 隱ｲ驥代し繝槭Μ繝ｼ繧る∽ｿ｡
    summary = self.billing.get_summary()
    self.discord.send_message(f"```\n{summary}\n```")
    self.line.send_message(summary)
```

## 繧｢繝・・繧ｰ繝ｬ繝ｼ繝画婿豕・

### 譌｢蟄倥す繧ｹ繝・Β縺九ｉ縺ｮ繧｢繝・・繧ｰ繝ｬ繝ｼ繝・

```bash
# 譌｢蟄倥す繧ｹ繝・Β繧貞●豁｢
sudo systemctl stop autonomous-ai.service
sudo systemctl stop line-bot.service

# 繝輔ぃ繧､繝ｫ繧偵ヰ繝・け繧｢繝・・
cp -r /home/pi/BCNOFNe_v2 /home/pi/BCNOFNe_v2.backup

# 譁ｰ縺励＞繝輔ぃ繧､繝ｫ縺ｧ荳頑嶌縺・
cd /home/pi
unzip autonomous_ai_system_v2_1_fixed.zip
cd BCNOFNe_v2

# .env繝輔ぃ繧､繝ｫ繧偵さ繝斐・・域里蟄倥・險ｭ螳壹ｒ邯ｭ謖・ｼ・
cp /home/pi/BCNOFNe_v2/.env .env

# 繧ｷ繧ｹ繝・Β繧貞・襍ｷ蜍・
sudo systemctl daemon-reload
sudo systemctl start autonomous-ai.service
sudo systemctl start line-bot.service
```

## 蜍穂ｽ懃｢ｺ隱・

### 1. LINE Bot繧ｵ繝ｼ繝舌・縺梧ｭ｣蟶ｸ縺ｫ襍ｷ蜍輔＠縺ｦ縺・ｋ縺狗｢ｺ隱・

```bash
sudo systemctl status line-bot.service
```

莉･荳九・繧医≧縺ｪ繝ｭ繧ｰ縺瑚｡ｨ遉ｺ縺輔ｌ繧後・謌仙粥・・
```
笳・line-bot.service - LINE Bot Webhook Server
   Active: active (running)
   ...
   LINE Bot Webhook繧ｵ繝ｼ繝舌・繧定ｵｷ蜍輔＠縺ｾ縺・..
   繝昴・繝・ 5000
   * Running on all addresses (0.0.0.0)
   * Running on http://127.0.0.1:5000
```

### 2. 襍ｷ蜍暮夂衍縺・蝗槭□縺鷹∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱・

Discord縺ｮ`#ai-notifications`繝√Ε繝ｳ繝阪Ν縺ｧ縲∬ｵｷ蜍暮夂衍縺・蝗槭□縺鷹∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱阪・

### 3. 螳溯｡後Ο繧ｰ縺梧ｭ｣蟶ｸ縺ｫ騾∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱・

10蝗槭↓1蝗槭∝ｮ溯｡後Ο繧ｰ縺碁∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱搾ｼ医う繝・Ξ繝ｼ繧ｷ繝ｧ繝ｳ #10, #20, #30...・峨・

### 4. LINE縺ｧ逶ｮ讓呵ｨｭ螳壹′蜍穂ｽ懊☆繧九％縺ｨ繧堤｢ｺ隱・

LINE縺ｧ莉･荳九・繝｡繝・そ繝ｼ繧ｸ繧帝∽ｿ｡・・
```
繝ｩ繧ｺ繝代う縺ｮCPU貂ｩ蠎ｦ繧堤｢ｺ隱阪＠縺ｦ
```

謨ｰ遘貞ｾ後↓莉･荳九・霑比ｿ｡縺梧擂繧九％縺ｨ繧堤｢ｺ隱搾ｼ・
```
笨・逶ｮ讓吶ｒ險ｭ螳壹＠縺ｾ縺励◆:
繝ｩ繧ｺ繝代う縺ｮCPU貂ｩ蠎ｦ繧堤｢ｺ隱阪＠縺ｦ
```

## 繝医Λ繝悶Ν繧ｷ繝･繝ｼ繝・ぅ繝ｳ繧ｰ

### LINE Bot繧ｵ繝ｼ繝舌・縺瑚ｵｷ蜍輔＠縺ｪ縺・ｴ蜷・

```bash
# 繝ｭ繧ｰ繧堤｢ｺ隱・
sudo journalctl -u line-bot.service -n 50

# 謇句虚縺ｧ襍ｷ蜍輔＠縺ｦ繧ｨ繝ｩ繝ｼ繧堤｢ｺ隱・
cd /home/pi/BCNOFNe_v2
source venv/bin/activate
python3 src/line_bot.py
```

### 襍ｷ蜍暮夂衍縺碁∽ｿ｡縺輔ｌ縺ｪ縺・ｴ蜷・

```bash
# 襍ｷ蜍輔ヵ繝ｩ繧ｰ繝輔ぃ繧､繝ｫ繧貞炎髯､
rm /home/pi/BCNOFNe_v2/.startup_flag

# 繧ｷ繧ｹ繝・Β繧貞・襍ｷ蜍・
sudo systemctl restart autonomous-ai.service
```

### 螳溯｡後Ο繧ｰ縺碁∽ｿ｡縺輔ｌ縺ｪ縺・ｴ蜷・

```bash
# 繝｡繧､繝ｳ繧ｷ繧ｹ繝・Β縺ｮ繝ｭ繧ｰ繧堤｢ｺ隱・
sudo journalctl -u autonomous-ai.service -n 100
```

## 螟画峩繝輔ぃ繧､繝ｫ荳隕ｧ

- `src/line_bot.py`: 繝・せ繝医さ繝ｼ繝峨ｒWebhook繧ｵ繝ｼ繝舌・襍ｷ蜍輔↓螟画峩
- `src/main.py`: check_line_commands縺ｮ驥崎､・他縺ｳ蜃ｺ縺励ｒ蜑企勁縲∬ｵｷ蜍輔ヵ繝ｩ繧ｰ繝√ぉ繝・け繧定ｿｽ蜉
- `src/startup_flag.py`: 襍ｷ蜍輔ヵ繝ｩ繧ｰ邂｡逅・け繝ｩ繧ｹ繧呈眠隕剰ｿｽ蜉

## 譌｢遏･縺ｮ蝠城｡・

縺ｪ縺・

## 谺｡蝗槭い繝・・繝・・繝井ｺ亥ｮ・

- LINE Bot SDK v3縺ｸ縺ｮ遘ｻ陦・
- Tailscale + Caddy縺ｫ繧医ｋ蝗ｺ螳啅RL蟇ｾ蠢・
- 繧医ｊ隧ｳ邏ｰ縺ｪ螳溯｡後Ο繧ｰ・医さ繝槭Φ繝牙・蜉帙・荳驛ｨ繧貞性繧√ｋ・・
