# LINE Bot蛻ｶ蠕｡讖溯・繧ｻ繝・ヨ繧｢繝・・繧ｬ繧､繝・

縺薙・繧ｬ繧､繝峨〒縺ｯ縲´INE縺九ｉAI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医ｒ縲悟●豁｢縲阪悟・髢九阪〒縺阪ｋ繧医≧縺ｫ縺吶ｋ險ｭ螳壹ｒ隱ｬ譏弱＠縺ｾ縺吶・

## 讎りｦ・

LINE Bot繧ｵ繝ｼ繝舌・繧堤峡遶九＠縺溘・繝ｭ繧ｻ繧ｹ縺ｨ縺励※蜍穂ｽ懊＆縺帙´INE縺九ｉ縺ｮ繧ｳ繝槭Φ繝峨〒AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医ｒ蛻ｶ蠕｡縺ｧ縺阪ｋ繧医≧縺ｫ縺励∪縺吶・

### 蟇ｾ蠢懊さ繝槭Φ繝・

| 繧ｳ繝槭Φ繝・| 蜍穂ｽ・|
|---------|------|
| `蛛懈ｭ｢`, `繧ｹ繝医ャ繝輿, `stop` | AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医ｒ蛛懈ｭ｢ |
| `蜀埼幕`, `襍ｷ蜍描, `start` | AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医ｒ襍ｷ蜍・|
| `迥ｶ諷義, `繧ｹ繝・・繧ｿ繧ｹ`, `status` | AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医・迥ｶ諷九ｒ遒ｺ隱・|

---

## 繧ｻ繝・ヨ繧｢繝・・謇矩・

### 1. sudoers險ｭ螳壹・繧､繝ｳ繧ｹ繝医・繝ｫ

pi繝ｦ繝ｼ繧ｶ繝ｼ縺後ヱ繧ｹ繝ｯ繝ｼ繝峨↑縺励〒`systemctl`繧ｳ繝槭Φ繝峨ｒ螳溯｡後〒縺阪ｋ繧医≧縺ｫ縺励∪縺吶・

```bash
# sudoers險ｭ螳壹ヵ繧｡繧､繝ｫ繧偵さ繝斐・
sudo cp /home/pi/BCNOFNe_v2/systemd/autonomous-ai-sudoers /etc/sudoers.d/autonomous-ai

# 讓ｩ髯舌ｒ險ｭ螳・
sudo chmod 0440 /etc/sudoers.d/autonomous-ai

# 讒区枚繝√ぉ繝・け
sudo visudo -c -f /etc/sudoers.d/autonomous-ai
```

**驥崎ｦ・*: 讒区枚繧ｨ繝ｩ繝ｼ縺後≠繧句ｴ蜷医・縲√す繧ｹ繝・Β縺ｫ繝ｭ繧ｰ繧､繝ｳ縺ｧ縺阪↑縺上↑繧句庄閭ｽ諤ｧ縺後≠繧翫∪縺吶ょｿ・★`visudo -c`縺ｧ遒ｺ隱阪＠縺ｦ縺上□縺輔＞縲・

---

### 2. LINE Bot繧ｵ繝ｼ繝舌・縺ｮ譖ｴ譁ｰ

菫ｮ豁｣貂医∩縺ｮ`line_bot.py`繧帝・鄂ｮ縺励∪縺吶・

```bash
# 譌｢蟄倥・LINE Bot繧ｵ繝ｼ繝舌・繧貞●豁｢
sudo systemctl stop line-bot.service

# 譁ｰ縺励＞繝輔ぃ繧､繝ｫ縺ｧ荳頑嶌縺・
cp /home/pi/BCNOFNe_v2/src/line_bot.py /home/pi/BCNOFNe_v2/src/

# LINE Bot繧ｵ繝ｼ繝舌・繧貞・襍ｷ蜍・
sudo systemctl start line-bot.service

# 迥ｶ諷狗｢ｺ隱・
sudo systemctl status line-bot.service
```

---

### 3. 蜍穂ｽ懃｢ｺ隱・

#### 3-1. 迥ｶ諷狗｢ｺ隱・

LINE縺ｧ縲檎憾諷九阪→騾∽ｿ｡縺励※縲∫樟蝨ｨ縺ｮ迥ｶ諷九ｒ遒ｺ隱阪＠縺ｾ縺吶・

**譛溷ｾ・＆繧後ｋ霑比ｿ｡**:
```
笨・AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝・ 遞ｼ蜒堺ｸｭ

蛛懈ｭ｢縺吶ｋ縺ｫ縺ｯ縲悟●豁｢縲阪→騾∽ｿ｡縺励※縺上□縺輔＞縲・
```

#### 3-2. 蛛懈ｭ｢繝・せ繝・

LINE縺ｧ縲悟●豁｢縲阪→騾∽ｿ｡縺励∪縺吶・

**譛溷ｾ・＆繧後ｋ霑比ｿ｡**:
```
竢ｹ・・AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医ｒ蛛懈ｭ｢縺励∪縺励◆

蜀埼幕縺吶ｋ縺ｫ縺ｯ縲悟・髢九阪→騾∽ｿ｡縺励※縺上□縺輔＞縲・
```

Discord縺ｧ蛛懈ｭ｢騾夂衍縺碁∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱阪＠縺ｾ縺吶・

#### 3-3. 蜀埼幕繝・せ繝・

LINE縺ｧ縲悟・髢九阪→騾∽ｿ｡縺励∪縺吶・

**譛溷ｾ・＆繧後ｋ霑比ｿ｡**:
```
噫 AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医ｒ襍ｷ蜍輔＠縺ｾ縺励◆

謨ｰ遘貞ｾ後↓蜍穂ｽ懊ｒ髢句ｧ九＠縺ｾ縺吶・
```

Discord縺ｧ襍ｷ蜍暮夂衍縺碁∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱阪＠縺ｾ縺吶・

---

## 繝医Λ繝悶Ν繧ｷ繝･繝ｼ繝・ぅ繝ｳ繧ｰ

### 繧ｨ繝ｩ繝ｼ: 縲茎udo: a password is required縲・

**蜴溷屏**: sudoers險ｭ螳壹′豁｣縺励￥繧､繝ｳ繧ｹ繝医・繝ｫ縺輔ｌ縺ｦ縺・∪縺帙ｓ縲・

**隗｣豎ｺ遲・*:
```bash
# sudoers險ｭ螳壹ｒ蜀阪う繝ｳ繧ｹ繝医・繝ｫ
sudo cp /home/pi/BCNOFNe_v2/systemd/autonomous-ai-sudoers /etc/sudoers.d/autonomous-ai
sudo chmod 0440 /etc/sudoers.d/autonomous-ai
sudo visudo -c -f /etc/sudoers.d/autonomous-ai
```

### 繧ｨ繝ｩ繝ｼ: 縲悟●豁｢縺ｫ螟ｱ謨励＠縺ｾ縺励◆縲・

**蜴溷屏**: AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医し繝ｼ繝薙せ縺悟ｭ伜惠縺励↑縺・°縲∵里縺ｫ蛛懈ｭ｢縺励※縺・∪縺吶・

**隗｣豎ｺ遲・*:
```bash
# 繧ｵ繝ｼ繝薙せ縺ｮ迥ｶ諷九ｒ遒ｺ隱・
sudo systemctl status autonomous-ai.service

# 繧ｵ繝ｼ繝薙せ縺悟ｭ伜惠縺励↑縺・ｴ蜷医・繧､繝ｳ繧ｹ繝医・繝ｫ
sudo cp /home/pi/BCNOFNe_v2/systemd/autonomous-ai.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable autonomous-ai.service
```

### LINE Bot繧ｵ繝ｼ繝舌・縺瑚ｵｷ蜍輔＠縺ｪ縺・

**蜴溷屏**: 迺ｰ蠅・､画焚縺梧ｭ｣縺励￥險ｭ螳壹＆繧後※縺・∪縺帙ｓ縲・

**隗｣豎ｺ遲・*:
```bash
# .env繝輔ぃ繧､繝ｫ繧堤｢ｺ隱・
cat /home/pi/BCNOFNe_v2/.env

# 莉･荳九・螟画焚縺瑚ｨｭ螳壹＆繧後※縺・ｋ縺狗｢ｺ隱・
# LINE_CHANNEL_ACCESS_TOKEN
# LINE_CHANNEL_SECRET
# LINE_TARGET_USER_ID
```

---

## 繧ｻ繧ｭ繝･繝ｪ繝・ぅ荳翫・豕ｨ諢・

1. **sudoers險ｭ螳壹・譛蟆城剞縺ｮ讓ｩ髯舌・縺ｿ莉倅ｸ・*
   - `autonomous-ai.service`縺ｮ謫堺ｽ懊・縺ｿ險ｱ蜿ｯ
   - 莉悶・繧ｵ繝ｼ繝薙せ繧Яsudo su`縺ｪ縺ｩ縺ｯ險ｱ蜿ｯ縺励※縺・∪縺帙ｓ

2. **LINE Bot繧ｵ繝ｼ繝舌・縺ｯ蟶ｸ譎らｨｼ蜒・*
   - Webhook繧貞女菫｡縺吶ｋ縺溘ａ縲∝ｸｸ縺ｫ蜍穂ｽ懊＠縺ｦ縺・ｋ蠢・ｦ√′縺ゅｊ縺ｾ縺・
   - AI繧ｨ繝ｼ繧ｸ繧ｧ繝ｳ繝医・縺ｿ蛛懈ｭ｢/襍ｷ蜍輔〒縺阪∪縺・

3. **ngrok縺ｮ繧ｻ繧ｭ繝･繝ｪ繝・ぅ**
   - ngrok縺ｮ辟｡譁吶・繝ｩ繝ｳ縺ｯ8譎る俣縺ｧ蛻・妙縺輔ｌ縺ｾ縺・
   - 譛画侭繝励Λ繝ｳ縺ｾ縺溘・Tailscale縺ｮ菴ｿ逕ｨ繧呈耳螂ｨ縺励∪縺・

---

## 繧医￥縺ゅｋ雉ｪ蝠・

### Q: LINE Bot繧ｵ繝ｼ繝舌・繧ょ●豁｢縺ｧ縺阪∪縺吶°・・

A: 縺ｧ縺阪∪縺吶′縲∵耳螂ｨ縺励∪縺帙ｓ縲・INE Bot繧ｵ繝ｼ繝舌・繧貞●豁｢縺吶ｋ縺ｨ縲´INE縺九ｉ縺ｮ繧ｳ繝槭Φ繝峨ｒ蜿嶺ｿ｡縺ｧ縺阪↑縺上↑繧翫∪縺吶・

### Q: 隍・焚縺ｮ繝ｦ繝ｼ繧ｶ繝ｼ縺九ｉ蛻ｶ蠕｡縺ｧ縺阪∪縺吶°・・

A: 迴ｾ蝨ｨ縺ｯ`LINE_TARGET_USER_ID`縺ｫ險ｭ螳壹＆繧後◆繝ｦ繝ｼ繧ｶ繝ｼ縺ｮ縺ｿ縺ｧ縺吶り､・焚繝ｦ繝ｼ繧ｶ繝ｼ蟇ｾ蠢懊・莉雁ｾ後・繧｢繝・・繝・・繝医〒螳溯｣・ｺ亥ｮ壹〒縺吶・

### Q: Discord Bot縺ｧ繧ょ酔縺倥％縺ｨ縺後〒縺阪∪縺吶°・・

A: 蜿ｯ閭ｽ縺ｧ縺吶ょ酔讒倥・莉慕ｵ・∩繧奪iscord Bot縺ｫ繧ょｮ溯｣・〒縺阪∪縺吶・

---

## 谺｡縺ｮ繧ｹ繝・ャ繝・

- [繝｡繝｢繝ｪ邂｡逅・ぎ繧､繝云(MEMORY_MANAGEMENT.md)
- [繧ｳ繧ｹ繝育ｮ｡逅・ぎ繧､繝云(COST_MANAGEMENT.md)
- [繝医Λ繝悶Ν繧ｷ繝･繝ｼ繝・ぅ繝ｳ繧ｰ](TROUBLESHOOTING.md)
