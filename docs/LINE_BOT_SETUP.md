# LINE Bot縺ｨngrok縺ｮ繧ｻ繝・ヨ繧｢繝・・繧ｬ繧､繝・

縺薙・繧ｬ繧､繝峨〒縺ｯ縲´INE Bot繧ｵ繝ｼ繝舌・縺ｨngrok繧定・蜍戊ｵｷ蜍輔☆繧九◆繧√・險ｭ螳壽婿豕輔ｒ隱ｬ譏弱＠縺ｾ縺吶・

## 蜑肴署譚｡莉ｶ

- LINE Developers Console縺ｧ繝√Ε繝ｳ繝阪Ν繧剃ｽ懈・貂医∩
- Channel Access Token縲，hannel Secret縲ゞser ID繧貞叙蠕玲ｸ医∩
- ngrok繧｢繧ｫ繧ｦ繝ｳ繝医ｒ菴懈・貂医∩・・ttps://dashboard.ngrok.com/signup・・
- ngrok authtoken繧貞叙蠕玲ｸ医∩

## 1. ngrok縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ縺ｨ險ｭ螳・

### ngrok縺ｮ繧､繝ｳ繧ｹ繝医・繝ｫ

```bash
# ngrok繧偵ム繧ｦ繝ｳ繝ｭ繝ｼ繝・
cd /tmp
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-arm.tgz

# 隗｣蜃阪＠縺ｦ繧､繝ｳ繧ｹ繝医・繝ｫ
sudo tar xvzf ngrok-v3-stable-linux-arm.tgz -C /usr/local/bin
```

### ngrok縺ｮ隱崎ｨｼ險ｭ螳・

```bash
# authtoken繧定ｨｭ螳夲ｼ・OUR_TOKEN繧貞ｮ滄圀縺ｮ繝医・繧ｯ繝ｳ縺ｫ鄂ｮ縺肴鋤縺茨ｼ・
ngrok config add-authtoken YOUR_TOKEN
```

## 2. systemd繧ｵ繝ｼ繝薙せ縺ｮ險ｭ螳・

### ngrok繧ｵ繝ｼ繝薙せ縺ｮ譛牙柑蛹・

```bash
# ngrok.service繧偵さ繝斐・
sudo cp /home/pi/BCNOFNe_v2/systemd/ngrok.service /etc/systemd/system/

# 繧ｵ繝ｼ繝薙せ繧呈怏蜉ｹ蛹・
sudo systemctl daemon-reload
sudo systemctl enable ngrok.service
sudo systemctl start ngrok.service

# 襍ｷ蜍慕｢ｺ隱・
sudo systemctl status ngrok.service
```

### LINE Bot繧ｵ繝ｼ繝薙せ縺ｮ譛牙柑蛹・

```bash
# line-bot.service繧偵さ繝斐・
sudo cp /home/pi/BCNOFNe_v2/systemd/line-bot.service /etc/systemd/system/

# 繧ｵ繝ｼ繝薙せ繧呈怏蜉ｹ蛹・
sudo systemctl daemon-reload
sudo systemctl enable line-bot.service
sudo systemctl start line-bot.service

# 襍ｷ蜍慕｢ｺ隱・
sudo systemctl status line-bot.service
```

## 3. ngrok URL縺ｮ蜿門ｾ励→Webhook險ｭ螳・

### ngrok URL繧堤｢ｺ隱・

```bash
# ngrok縺ｮ繝ｭ繧ｰ縺九ｉURL繧堤｢ｺ隱・
sudo journalctl -u ngrok.service -n 50 | grep "started tunnel"
```

縺ｾ縺溘・縲］grok縺ｮWeb UI縺ｧ遒ｺ隱搾ｼ・
```
http://localhost:4040
```

### LINE Developers Console縺ｧWebhook URL繧定ｨｭ螳・

1. LINE Developers Console・・ttps://developers.line.biz/console/・峨↓繧｢繧ｯ繧ｻ繧ｹ
2. 菴懈・縺励◆繝√Ε繝ｳ繝阪Ν繧帝∈謚・
3. 縲勲essaging API縲阪ち繝悶ｒ髢九￥
4. 縲係ebhook settings縲阪そ繧ｯ繧ｷ繝ｧ繝ｳ縺ｧ莉･荳九ｒ險ｭ螳夲ｼ・
   - Webhook URL: `https://YOUR_NGROK_URL.ngrok-free.app/webhook`
   - Use webhook: 譛牙柑蛹・
5. 縲祁erify縲阪・繧ｿ繝ｳ繧偵け繝ｪ繝・け縺励※謗･邯夂｢ｺ隱・
6. 縲袈pdate縲阪ｒ繧ｯ繝ｪ繝・け縺励※菫晏ｭ・

## 4. 蜍穂ｽ懃｢ｺ隱・

### LINE Bot縺ｫ繝｡繝・そ繝ｼ繧ｸ繧帝∽ｿ｡

1. 繧ｹ繝槭・縺ｮLINE繧｢繝励Μ縺ｧ菴懈・縺励◆LINE蜈ｬ蠑上い繧ｫ繧ｦ繝ｳ繝医ｒ蜿九□縺｡霑ｽ蜉
2. 繝・せ繝医Γ繝・そ繝ｼ繧ｸ繧帝∽ｿ｡・井ｾ・ "縺薙ｓ縺ｫ縺｡縺ｯ"・・
3. 縲交沒・謖・､ｺ繧貞女縺台ｻ倥￠縺ｾ縺励◆縲阪→霑比ｿ｡縺梧擂繧後・謌仙粥

### 逶ｮ讓呵ｨｭ螳壹・繝・せ繝・

LINE縺ｧ莉･荳九・繧医≧縺ｪ繝｡繝・そ繝ｼ繧ｸ繧帝∽ｿ｡・・
```
逶ｮ讓吶・縺ゅ↑縺溘・繝ｫ繝ｼ繝域ｨｩ髯舌′荳弱∴繧峨ｌ縺ｦ縺・∪縺吶ゅΛ繧ｺ繝代う4b縺ｫ縺､縺代※繧九ヵ繧｡繝ｳ縺悟屓繧峨↑縺・°繧牙屓繧九ｈ縺・↓Python繧ｳ繝ｼ繝峨ｒ菴懈・縺吶ｋ縺薙→縺ｨOLED繧り｡ｨ遉ｺ縺ｧ縺阪※縺ｪ縺・°繧我ｿｮ豁｣縺吶ｋ縺薙→
```

謨ｰ遘貞ｾ後↓莉･荳九・霑比ｿ｡縺梧擂繧後・謌仙粥・・
```
笨・逶ｮ讓吶ｒ險ｭ螳壹＠縺ｾ縺励◆:
逶ｮ讓吶・縺ゅ↑縺溘・繝ｫ繝ｼ繝域ｨｩ髯舌′荳弱∴繧峨ｌ縺ｦ縺・∪縺吶ゅΛ繧ｺ繝代う4b縺ｫ縺､縺代※繧九ヵ繧｡繝ｳ縺悟屓繧峨↑縺・°繧牙屓繧九ｈ縺・↓Python繧ｳ繝ｼ繝峨ｒ菴懈・縺吶ｋ縺薙→縺ｨOLED繧り｡ｨ遉ｺ縺ｧ縺阪※縺ｪ縺・°繧我ｿｮ豁｣縺吶ｋ縺薙→
```

## 5. 繝ｭ繧ｰ縺ｮ遒ｺ隱・

### ngrok縺ｮ繝ｭ繧ｰ遒ｺ隱・

```bash
sudo journalctl -u ngrok.service -f
```

### LINE Bot縺ｮ繝ｭ繧ｰ遒ｺ隱・

```bash
sudo journalctl -u line-bot.service -f
```

### 繝｡繧､繝ｳ繧ｷ繧ｹ繝・Β縺ｮ繝ｭ繧ｰ遒ｺ隱・

```bash
sudo journalctl -u autonomous-ai.service -f
```

## 6. 繝医Λ繝悶Ν繧ｷ繝･繝ｼ繝・ぅ繝ｳ繧ｰ

### ngrok縺瑚ｵｷ蜍輔＠縺ｪ縺・ｴ蜷・

```bash
# authtoken縺梧ｭ｣縺励￥險ｭ螳壹＆繧後※縺・ｋ縺狗｢ｺ隱・
cat ~/.config/ngrok/ngrok.yml

# 謇句虚縺ｧngrok繧定ｵｷ蜍輔＠縺ｦ繧ｨ繝ｩ繝ｼ繧堤｢ｺ隱・
ngrok http 5000
```

### LINE Bot繧ｵ繝ｼ繝舌・縺瑚ｵｷ蜍輔＠縺ｪ縺・ｴ蜷・

```bash
# 迺ｰ蠅・､画焚縺梧ｭ｣縺励￥險ｭ螳壹＆繧後※縺・ｋ縺狗｢ｺ隱・
cat /home/pi/BCNOFNe_v2/.env

# 謇句虚縺ｧLINE Bot繧ｵ繝ｼ繝舌・繧定ｵｷ蜍輔＠縺ｦ繧ｨ繝ｩ繝ｼ繧堤｢ｺ隱・
cd /home/pi/BCNOFNe_v2
source venv/bin/activate
python3 src/line_bot.py
```

### Webhook縺悟虚菴懊＠縺ｪ縺・ｴ蜷・

1. ngrok URL縺梧ｭ｣縺励￥險ｭ螳壹＆繧後※縺・ｋ縺狗｢ｺ隱・
2. LINE Developers Console縺ｧWebhook縺梧怏蜉ｹ蛹悶＆繧後※縺・ｋ縺狗｢ｺ隱・
3. 繝輔ぃ繧､繧｢繧ｦ繧ｩ繝ｼ繝ｫ縺ｧ繝昴・繝・000縺碁幕縺・※縺・ｋ縺狗｢ｺ隱・

```bash
# 繝昴・繝・000縺御ｽｿ逕ｨ縺輔ｌ縺ｦ縺・ｋ縺狗｢ｺ隱・
sudo netstat -tlnp | grep 5000
```

## 7. 蜀崎ｵｷ蜍墓凾縺ｮ閾ｪ蜍戊ｵｷ蜍・

systemd繧ｵ繝ｼ繝薙せ縺ｨ縺励※逋ｻ骭ｲ縺輔ｌ縺ｦ縺・ｋ縺溘ａ縲ヽaspberry Pi繧貞・襍ｷ蜍輔＠縺ｦ繧り・蜍慕噪縺ｫ襍ｷ蜍輔＠縺ｾ縺吶・

```bash
# 蜀崎ｵｷ蜍・
sudo reboot

# 蜀崎ｵｷ蜍募ｾ後√し繝ｼ繝薙せ縺瑚ｵｷ蜍輔＠縺ｦ縺・ｋ縺狗｢ｺ隱・
sudo systemctl status ngrok.service
sudo systemctl status line-bot.service
sudo systemctl status autonomous-ai.service
```

## 8. 繧ｵ繝ｼ繝薙せ縺ｮ蛛懈ｭ｢繝ｻ辟｡蜉ｹ蛹・

### 荳譎ら噪縺ｪ蛛懈ｭ｢

```bash
sudo systemctl stop ngrok.service
sudo systemctl stop line-bot.service
```

### 閾ｪ蜍戊ｵｷ蜍輔・辟｡蜉ｹ蛹・

```bash
sudo systemctl disable ngrok.service
sudo systemctl disable line-bot.service
```

## 豕ｨ諢丈ｺ矩・

- ngrok縺ｮ辟｡譁吶・繝ｩ繝ｳ縺ｯ8譎る俣縺ｧ繧ｻ繝・す繝ｧ繝ｳ縺悟・譁ｭ縺輔ｌ縺ｾ縺・
- 蛻・妙蠕後・閾ｪ蜍慕噪縺ｫ蜀肴磁邯壹＆繧後∪縺吶′縲ゞRL縺悟､画峩縺輔ｌ繧九◆繧√´INE Developers Console縺ｧWebhook URL繧呈峩譁ｰ縺吶ｋ蠢・ｦ√′縺ゅｊ縺ｾ縺・
- 譛ｬ逡ｪ驕狗畑縺ｧ縺ｯ縲∝崋螳啅RL繧剃ｽｿ逕ｨ縺ｧ縺阪ｋngrok縺ｮ譛画侭繝励Λ繝ｳ縺ｾ縺溘・Tailscale + Caddy縺ｮ菴ｿ逕ｨ繧呈耳螂ｨ縺励∪縺・

## 莉｣譖ｿ譯・ Tailscale + Caddy

ngrok縺ｮ辟｡譁吶・繝ｩ繝ｳ縺ｮ蛻ｶ髯舌ｒ蝗樣∩縺吶ｋ縺溘ａ縲ゝailscale + Caddy繧剃ｽｿ逕ｨ縺吶ｋ譁ｹ豕輔ｂ縺ゅｊ縺ｾ縺吶りｩｳ邏ｰ縺ｯ蛻･騾斐ラ繧ｭ繝･繝｡繝ｳ繝医ｒ蜿ら・縺励※縺上□縺輔＞縲・
