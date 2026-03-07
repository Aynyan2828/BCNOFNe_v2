# OLED繝ｻ繝輔ぃ繝ｳ蛻ｶ蠕｡ - 繧､繝ｳ繧ｹ繝医・繝ｫ繧ｬ繧､繝・

---

## 1. 讎りｦ・

縺薙・繧ｬ繧､繝峨〒縺ｯ縲ヽaspberry Pi 4B逕ｨMini Tower繧ｯ繝ｼ繝ｩ繝ｼ縺ｫ莉伜ｱ槭☆繧軌LED繝・ぅ繧ｹ繝励Ξ繧､縺ｨPWM繝輔ぃ繝ｳ繧貞宛蠕｡縺励√す繧ｹ繝・Β迥ｶ諷九→AI迥ｶ諷九ｒ繝ｪ繧｢繝ｫ繧ｿ繧､繝陦ｨ遉ｺ縺吶ｋ繧ｷ繧ｹ繝・Β縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ謇矩・ｒ隱ｬ譏弱＠縺ｾ縺吶・

**蜑肴署譚｡莉ｶ:**
- Raspberry Pi 4B
- Raspberry Pi OS (Bullseye or later)
- Mini Tower繧ｯ繝ｼ繝ｩ繝ｼ・・LED繝ｻ繝輔ぃ繝ｳ莉倥″・・
- 繧､繝ｳ繧ｿ繝ｼ繝阪ャ繝域磁邯・

---

## 2. 繝上・繝峨え繧ｧ繧｢縺ｮ繧ｻ繝・ヨ繧｢繝・・

1.  **Mini Tower繧ｯ繝ｼ繝ｩ繝ｼ縺ｮ邨・∩遶九※**
    - 繧ｯ繝ｼ繝ｩ繝ｼ縺ｮ蜿匁桶隱ｬ譏取嶌縺ｫ蠕薙▲縺ｦ縲ヽaspberry Pi 4B縺ｫ豁｣縺励￥蜿悶ｊ莉倥￠縺ｦ縺上□縺輔＞縲・
    - OLED縺ｨ繝輔ぃ繝ｳ縺ｮ繧ｱ繝ｼ繝悶Ν縺隈PIO繝斐Φ縺ｫ豁｣縺励￥謗･邯壹＆繧後※縺・ｋ縺薙→繧堤｢ｺ隱阪＠縺ｦ縺上□縺輔＞縲・

2.  **GPIO謗･邯壹・遒ｺ隱・*
    - **OLED**: I2C繝斐Φ・・DA: GPIO 2, SCL: GPIO 3・・
    - **繝輔ぃ繝ｳ**: PWM繝斐Φ・・PIO 18・・

---

## 3. OS縺ｮ蛻晄悄險ｭ螳・

### 3.1 I2C縺ｨPWM縺ｮ譛牙柑蛹・

1.  **繧ｿ繝ｼ繝溘リ繝ｫ繧帝幕縺阪～raspi-config` 繧貞ｮ溯｡後＠縺ｾ縺吶・*
    ```bash
    sudo raspi-config
    ```

2.  **I2C繧呈怏蜉ｹ蛹悶＠縺ｾ縺吶・*
    - `3 Interface Options` 竊・`I5 I2C` 竊・`<Yes>` 繧帝∈謚槭＠縺ｦ譛牙柑蛹悶＠縺ｾ縺吶・

3.  **PWM繧呈怏蜉ｹ蛹悶＠縺ｾ縺吶・*
    - `/boot/config.txt` 繧堤ｷｨ髮・＠縺ｾ縺吶・
    ```bash
    sudo nano /boot/config.txt
    ```
    - 繝輔ぃ繧､繝ｫ縺ｮ譛ｫ蟆ｾ縺ｫ莉･荳九・陦後ｒ霑ｽ險倥＠縺ｾ縺吶・
    ```
    # PWM繝輔ぃ繝ｳ蛻ｶ蠕｡繧呈怏蜉ｹ蛹・
    dtoverlay=pwm,pin=18,func=2
    ```
    - `Ctrl+X` 竊・`Y` 竊・`Enter` 縺ｧ菫晏ｭ倥＠縺ｦ邨ゆｺ・＠縺ｾ縺吶・

4.  **蜀崎ｵｷ蜍輔＠縺ｾ縺吶・*
    ```bash
    sudo reboot
    ```

### 3.2 繝ｦ繝ｼ繧ｶ繝ｼ縺ｮ讓ｩ髯占ｨｭ螳・

1.  **迴ｾ蝨ｨ縺ｮ繝ｦ繝ｼ繧ｶ繝ｼ繧・`gpio` 縺ｨ `i2c` 繧ｰ繝ｫ繝ｼ繝励↓霑ｽ蜉縺励∪縺吶・*
    ```bash
    sudo usermod -a -G gpio,i2c $USER
    ```

2.  **險ｭ螳壹ｒ蜿肴丐縺輔○繧九◆繧√∽ｸ蠎ｦ繝ｭ繧ｰ繧｢繧ｦ繝医＠縺ｦ蜀榊ｺｦ繝ｭ繧ｰ繧､繝ｳ縺励∪縺吶・*

---

## 4. 蠢・ｦ√↑繝ｩ繧､繝悶Λ繝ｪ縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ

### 4.1 繧ｷ繧ｹ繝・Β繝代ャ繧ｱ繝ｼ繧ｸ縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ

```bash
sudo apt-get update
sudo apt-get install -y python3-dev python3-pip i2c-tools
```

### 4.2 Python繝代ャ繧ｱ繝ｼ繧ｸ縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ

1.  **繝励Ο繧ｸ繧ｧ繧ｯ繝医ョ繧｣繝ｬ繧ｯ繝医Μ縺ｫ遘ｻ蜍輔＠縺ｾ縺吶・*
    ```bash
    cd /home/pi/BCNOFNe_v2/hardware
    ```

2.  **`requirements.txt` 繧剃ｽｿ縺｣縺ｦ繧､繝ｳ繧ｹ繝医・繝ｫ縺励∪縺吶・*
    ```bash
    pip3 install -r requirements.txt
    ```

---

## 5. AI迥ｶ諷九ヵ繧｡繧､繝ｫ縺ｮ貅門ｙ

1.  **AI迥ｶ諷九ヵ繧｡繧､繝ｫ繧剃ｽ懈・縺励√ヱ繝ｼ繝溘ャ繧ｷ繝ｧ繝ｳ繧定ｨｭ螳壹＠縺ｾ縺吶・*
    ```bash
    sudo touch /var/run/ai_state.json
    sudo chmod 666 /var/run/ai_state.json
    ```

---

## 6. systemd繧ｵ繝ｼ繝薙せ縺ｮ逋ｻ骭ｲ

1.  **繧ｵ繝ｼ繝薙せ繝輔ぃ繧､繝ｫ繧偵さ繝斐・縺励∪縺吶・*
    ```bash
    sudo cp /home/pi/BCNOFNe_v2/systemd/oled-fan-controller.service /etc/systemd/system/
    ```

2.  **systemd繧偵Μ繝ｭ繝ｼ繝峨＠縺ｾ縺吶・*
    ```bash
    sudo systemctl daemon-reload
    ```

3.  **繧ｵ繝ｼ繝薙せ繧呈怏蜉ｹ蛹悶＠縺ｾ縺呻ｼ郁ｵｷ蜍墓凾縺ｫ閾ｪ蜍募ｮ溯｡鯉ｼ峨・*
    ```bash
    sudo systemctl enable oled-fan-controller.service
    ```

4.  **繧ｵ繝ｼ繝薙せ繧帝幕蟋九＠縺ｾ縺吶・*
    ```bash
    sudo systemctl start oled-fan-controller.service
    ```

---

## 7. 蜍穂ｽ懃｢ｺ隱・

### 7.1 繧ｵ繝ｼ繝薙せ縺ｮ繧ｹ繝・・繧ｿ繧ｹ遒ｺ隱・

```bash
sudo systemctl status oled-fan-controller.service
```

- `Active: active (running)` 縺ｨ陦ｨ遉ｺ縺輔ｌ縺ｦ縺・ｌ縺ｰ謌仙粥縺ｧ縺吶・

### 7.2 OLED繝・ぅ繧ｹ繝励Ξ繧､縺ｮ遒ｺ隱・

- OLED繝・ぅ繧ｹ繝励Ξ繧､縺ｫ繧ｷ繧ｹ繝・Β諠・ｱ・・PU貂ｩ蠎ｦ縲√Γ繝｢繝ｪ菴ｿ逕ｨ邇・↑縺ｩ・峨′陦ｨ遉ｺ縺輔ｌ縺ｦ縺・ｋ縺薙→繧堤｢ｺ隱阪＠縺ｾ縺吶・

### 7.3 繝輔ぃ繝ｳ縺ｮ蜍穂ｽ懃｢ｺ隱・

- CPU貂ｩ蠎ｦ縺ｫ蠢懊§縺ｦ繝輔ぃ繝ｳ縺ｮ蝗櫁ｻ｢謨ｰ縺悟､牙喧縺吶ｋ縺薙→繧堤｢ｺ隱阪＠縺ｾ縺吶・
- 莉･荳九・繧ｳ繝槭Φ繝峨〒CPU縺ｫ雋闕ｷ繧偵°縺代ｋ縺ｨ縲√ヵ繧｡繝ｳ縺ｮ蝗櫁ｻ｢謨ｰ縺御ｸ翫′繧九・縺壹〒縺吶・
    ```bash
    stress --cpu 1 --timeout 60
    ```

### 7.4 繝ｭ繧ｰ縺ｮ遒ｺ隱・

```bash
journalctl -u oled-fan-controller.service -f
```

- 繧ｨ繝ｩ繝ｼ縺悟・縺ｦ縺・↑縺・°遒ｺ隱阪＠縺ｾ縺吶・

---

## 8. 謫堺ｽ懊・繝九Η繧｢繝ｫ

### 8.1 繧ｵ繝ｼ繝薙せ縺ｮ邂｡逅・

| 繧ｳ繝槭Φ繝・| 隱ｬ譏・|
| :--- | :--- |
| `sudo systemctl start oled-fan-controller` | 繧ｵ繝ｼ繝薙せ繧帝幕蟋・|
| `sudo systemctl stop oled-fan-controller` | 繧ｵ繝ｼ繝薙せ繧貞●豁｢ |
| `sudo systemctl restart oled-fan-controller` | 繧ｵ繝ｼ繝薙せ繧貞・襍ｷ蜍・|
| `sudo systemctl status oled-fan-controller` | 繧ｵ繝ｼ繝薙せ縺ｮ迥ｶ諷九ｒ遒ｺ隱・|

### 8.2 AI迥ｶ諷九・陦ｨ遉ｺ

- OLED繝・ぅ繧ｹ繝励Ξ繧､縺ｮ4陦檎岼縺ｫ迴ｾ蝨ｨ縺ｮAI縺ｮ迥ｶ諷九′陦ｨ遉ｺ縺輔ｌ縺ｾ縺吶・
- 迥ｶ諷九・遞ｮ鬘・
    - `Idle`: 繧｢繧､繝峨Ν迥ｶ諷・
    - `Planning`: 繧ｿ繧ｹ繧ｯ險育判荳ｭ
    - `Acting`: 繧ｳ繝槭Φ繝牙ｮ溯｡御ｸｭ
    - `Moving Files`: 繝輔ぃ繧､繝ｫ遘ｻ蜍穂ｸｭ
    - `Error`: 繧ｨ繝ｩ繝ｼ逋ｺ逕・
    - `Wait Approval`: 隱ｲ驥第価隱榊ｾ・■

---

## 9. 繝医Λ繝悶Ν繧ｷ繝･繝ｼ繝・ぅ繝ｳ繧ｰ

### 9.1 OLED縺瑚｡ｨ遉ｺ縺輔ｌ縺ｪ縺・

1.  **I2C謗･邯壹ｒ遒ｺ隱阪＠縺ｾ縺吶・*
    ```bash
    i2cdetect -y 1
    ```
    - `3c` 縺瑚｡ｨ遉ｺ縺輔ｌ縺ｦ縺・ｌ縺ｰ縲＾LED縺ｯ隱崎ｭ倥＆繧後※縺・∪縺吶・

2.  **繧ｱ繝ｼ繝悶Ν縺ｮ謗･邯壹ｒ遒ｺ隱阪＠縺ｾ縺吶・*
    - SDA, SCL, VCC, GND縺梧ｭ｣縺励￥謗･邯壹＆繧後※縺・ｋ縺狗｢ｺ隱阪＠縺ｦ縺上□縺輔＞縲・

3.  **繝ｩ繧､繝悶Λ繝ｪ縺梧ｭ｣縺励￥繧､繝ｳ繧ｹ繝医・繝ｫ縺輔ｌ縺ｦ縺・ｋ縺狗｢ｺ隱阪＠縺ｾ縺吶・*

### 9.2 繝輔ぃ繝ｳ縺悟屓霆｢縺励↑縺・

1.  **GPIO謗･邯壹ｒ遒ｺ隱阪＠縺ｾ縺吶・*
    - GPIO 18縺ｫ豁｣縺励￥謗･邯壹＆繧後※縺・ｋ縺狗｢ｺ隱阪＠縺ｦ縺上□縺輔＞縲・

2.  **PWM縺梧怏蜉ｹ縺ｫ縺ｪ縺｣縺ｦ縺・ｋ縺狗｢ｺ隱阪＠縺ｾ縺吶・*
    - `/boot/config.txt` 縺ｮ險ｭ螳壹ｒ遒ｺ隱阪＠縺ｦ縺上□縺輔＞縲・

3.  **繝ｭ繧ｰ繧堤｢ｺ隱阪＠縺ｾ縺吶・*
    - `journalctl -u oled-fan-controller.service` 縺ｧ繧ｨ繝ｩ繝ｼ繝｡繝・そ繝ｼ繧ｸ繧堤｢ｺ隱阪＠縺ｦ縺上□縺輔＞縲・

---

**莉･荳翫〒縲＾LED繝ｻ繝輔ぃ繝ｳ蛻ｶ蠕｡繧ｷ繧ｹ繝・Β縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ縺ｯ螳御ｺ・〒縺吶・*
