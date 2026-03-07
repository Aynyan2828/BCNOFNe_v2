# 繝帙ャ繝医ヵ繧｣繝・け繧ｹ v2.2

## 譖ｴ譁ｰ譌･: 2026蟷ｴ2譛・3譌･

## 菫ｮ豁｣蜀・ｮｹ

### 蝠城｡・ LINE繧ｳ繝槭Φ繝芽ｪｭ縺ｿ蜿悶ｊ繧ｨ繝ｩ繝ｼ縲系ame 'json' is not defined縲・

**逞・憾**:
- 繝ｭ繧ｰ縺ｫ郢ｰ繧願ｿ斐＠莉･荳九・繧ｨ繝ｩ繝ｼ縺瑚｡ｨ遉ｺ縺輔ｌ繧具ｼ・
  ```
  [ERROR] LINE繧ｳ繝槭Φ繝芽ｪｭ縺ｿ蜿悶ｊ繧ｨ繝ｩ繝ｼ: name 'json' is not defined
  ```
- LINE縺九ｉ騾∽ｿ｡縺励◆繧ｳ繝槭Φ繝峨′隱ｭ縺ｿ蜿悶ｌ縺ｪ縺・
- AI縺梧眠縺励＞逶ｮ讓吶ｒ蜿励￠蜿悶ｌ縺ｪ縺・

**蜴溷屏**:
- `main.py`縺ｮ`check_line_commands`繝｡繧ｽ繝・ラ縺ｧ`json`繝｢繧ｸ繝･繝ｼ繝ｫ繧剃ｽｿ逕ｨ縺励※縺・ｋ縺後√う繝ｳ繝昴・繝医＆繧後※縺・↑縺・
- v2.1縺ｧ`check_line_commands`繝｡繧ｽ繝・ラ繧定ｿｽ蜉縺励◆髫帙↓縲～json`繝｢繧ｸ繝･繝ｼ繝ｫ縺ｮ繧､繝ｳ繝昴・繝医ｒ蠢倥ｌ縺ｦ縺・◆

**菫ｮ豁｣蜀・ｮｹ**:

### main.py縺ｫjson繝｢繧ｸ繝･繝ｼ繝ｫ縺ｮ繧､繝ｳ繝昴・繝医ｒ霑ｽ蜉

**菫ｮ豁｣蜑・*:
```python
import os
import sys
import time
import signal
from datetime import datetime
from typing import Optional
```

**菫ｮ豁｣蠕・*:
```python
import os
import sys
import time
import signal
import json
from datetime import datetime
from typing import Optional
```

**螟画峩繝輔ぃ繧､繝ｫ**: `src/main.py`

---

## 繧｢繝・・繧ｰ繝ｬ繝ｼ繝画婿豕・

### 譌｢蟄倥す繧ｹ繝・Β縺九ｉ縺ｮ繧｢繝・・繧ｰ繝ｬ繝ｼ繝・

```bash
# 譌｢蟄倥す繧ｹ繝・Β繧貞●豁｢
sudo systemctl stop autonomous-ai.service

# 繝輔ぃ繧､繝ｫ繧偵ヰ繝・け繧｢繝・・
cp -r /home/pi/BCNOFNe_v2 /home/pi/BCNOFNe_v2.backup

# 譁ｰ縺励＞繝輔ぃ繧､繝ｫ縺ｧ荳頑嶌縺・
cd /home/pi
unzip autonomous_ai_system_v2_2_json_fix.zip
cd BCNOFNe_v2

# .env繝輔ぃ繧､繝ｫ繧偵さ繝斐・・域里蟄倥・險ｭ螳壹ｒ邯ｭ謖・ｼ・
cp /home/pi/BCNOFNe_v2/.env .env

# 繧ｷ繧ｹ繝・Β繧貞・襍ｷ蜍・
sudo systemctl daemon-reload
sudo systemctl start autonomous-ai.service
```

---

## 蜍穂ｽ懃｢ｺ隱・

### 1. 繧ｨ繝ｩ繝ｼ繝ｭ繧ｰ縺梧ｶ医∴縺溘％縺ｨ繧堤｢ｺ隱・

```bash
sudo journalctl -u autonomous-ai.service -n 100 -f
```

莉･荳九・繧ｨ繝ｩ繝ｼ縺瑚｡ｨ遉ｺ縺輔ｌ縺ｪ縺上↑繧九％縺ｨ繧堤｢ｺ隱搾ｼ・
```
[ERROR] LINE繧ｳ繝槭Φ繝芽ｪｭ縺ｿ蜿悶ｊ繧ｨ繝ｩ繝ｼ: name 'json' is not defined
```

### 2. LINE縺ｧ逶ｮ讓呵ｨｭ螳壹′蜍穂ｽ懊☆繧九％縺ｨ繧堤｢ｺ隱・

LINE縺ｧ莉･荳九・繝｡繝・そ繝ｼ繧ｸ繧帝∽ｿ｡・・
```
繝ｩ繧ｺ繝代う縺ｮCPU貂ｩ蠎ｦ繧堤｢ｺ隱阪＠縺ｦ
```

謨ｰ遘貞ｾ後↓莉･荳九・霑比ｿ｡縺梧擂繧九％縺ｨ繧堤｢ｺ隱搾ｼ・
```
統 謖・､ｺ繧貞女縺台ｻ倥￠縺ｾ縺励◆
```

### 3. Discord縺ｧ譁ｰ縺励＞逶ｮ讓吶′陦ｨ遉ｺ縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱・

Discord縺ｮ`#ai-notifications`繝√Ε繝ｳ繝阪Ν縺ｧ莉･荳九・騾夂衍縺梧擂繧九％縺ｨ繧堤｢ｺ隱搾ｼ・
```
鐙 LINE縺九ｉ譁ｰ縺励＞逶ｮ讓吶ｒ蜿嶺ｿ｡:
繝ｩ繧ｺ繝代う縺ｮCPU貂ｩ蠎ｦ繧堤｢ｺ隱阪＠縺ｦ
```

### 4. AI縺梧眠縺励＞逶ｮ讓吶ｒ螳溯｡後☆繧九％縺ｨ繧堤｢ｺ隱・

謨ｰ蛻・ｾ後．iscord縺ｧ螳溯｡後Ο繧ｰ縺碁∽ｿ｡縺輔ｌ繧九％縺ｨ繧堤｢ｺ隱搾ｼ・
```
投 螳溯｡後Ο繧ｰ #XX

逶ｮ讓・ 繝ｩ繧ｺ繝代う縺ｮCPU貂ｩ蠎ｦ繧堤｢ｺ隱阪＠縺ｦ

ｧ AI縺ｮ諤晁・
vcgencmd繧ｳ繝槭Φ繝峨ｒ菴ｿ逕ｨ縺励※CPU貂ｩ蠎ｦ繧貞叙蠕励☆繧・

螳溯｡後さ繝槭Φ繝・
```bash
vcgencmd measure_temp
```

螳溯｡檎ｵ先棡:
笨・謌仙粥: 1 / 笶・螟ｱ謨・ 0
```

---

## 繝医Λ繝悶Ν繧ｷ繝･繝ｼ繝・ぅ繝ｳ繧ｰ

### 縺ｾ縺繧ｨ繝ｩ繝ｼ縺瑚｡ｨ遉ｺ縺輔ｌ繧句ｴ蜷・

```bash
# Python縺ｮ繧ｭ繝｣繝・す繝･繧偵け繝ｪ繧｢
cd /home/pi/BCNOFNe_v2
find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# 繧ｷ繧ｹ繝・Β繧貞・襍ｷ蜍・
sudo systemctl restart autonomous-ai.service
```

### LINE繧ｳ繝槭Φ繝峨′隱ｭ縺ｿ蜿悶ｌ縺ｪ縺・ｴ蜷・

```bash
# 繧ｳ繝槭Φ繝峨ヵ繧｡繧､繝ｫ縺ｮ繝代せ繧堤｢ｺ隱・
ls -la /home/pi/BCNOFNe_v2/commands/

# 繧ｳ繝槭Φ繝峨ヵ繧｡繧､繝ｫ縺ｮ蜀・ｮｹ繧堤｢ｺ隱・
cat /home/pi/BCNOFNe_v2/commands/user_commands.jsonl
```

---

## 螟画峩繝輔ぃ繧､繝ｫ荳隕ｧ

- `src/main.py`: `json`繝｢繧ｸ繝･繝ｼ繝ｫ縺ｮ繧､繝ｳ繝昴・繝医ｒ霑ｽ蜉

---

## 譌｢遏･縺ｮ蝠城｡・

### 1. AI縺悟ｭ伜惠縺励↑縺・ヵ繧｡繧､繝ｫ繧呈桃菴懊＠繧医≧縺ｨ縺吶ｋ

**逞・憾**:
```
head: 'draft_explanation_candidates_20260223_193135.txt' 繧・隱ｭ縺ｿ霎ｼ縺ｿ逕ｨ縺ｫ髢九￥縺薙→縺悟・譚･縺ｾ縺帙ｓ: 縺昴・繧医≧縺ｪ繝輔ぃ繧､繝ｫ繧・ョ繧｣繝ｬ繧ｯ繝医Μ縺ｯ縺ゅｊ縺ｾ縺帙ｓ
```

**蜴溷屏**: 蜿､縺・岼讓吶′谿九▲縺ｦ縺・ｋ

**蟇ｾ蜃ｦ豕・*:
```bash
# 逶ｮ讓吶ｒ繝ｪ繧ｻ繝・ヨ
cd /home/pi/BCNOFNe_v2
python3 << EOF
from agent_core import AutonomousAgent
from memory import MemoryManager

memory = MemoryManager()
agent = AutonomousAgent(memory)
agent.current_goal = "繧ｷ繧ｹ繝・Β縺ｮ迥ｶ諷九ｒ遒ｺ隱阪☆繧・
memory.save_state(agent.current_goal)
EOF

# 繧ｷ繧ｹ繝・Β繧貞・襍ｷ蜍・
sudo systemctl restart autonomous-ai.service
```

### 2. awk繧ｳ繝槭Φ繝峨′險ｱ蜿ｯ縺輔ｌ縺ｦ縺・↑縺・

**逞・憾**:
```
螳牙・諤ｧ繝√ぉ繝・け螟ｱ謨・ 險ｱ蜿ｯ縺輔ｌ縺ｦ縺・↑縺・さ繝槭Φ繝・ awk
```

**蜴溷屏**: `executor.py`縺ｮ繝帙Ρ繧､繝医Μ繧ｹ繝医↓`awk`縺悟性縺ｾ繧後※縺・↑縺・

**蟇ｾ蜃ｦ豕・*: 谺｡蝗槭い繝・・繝・・繝医〒`awk`, `sed`, `cut`縺ｪ縺ｩ縺ｮ蝓ｺ譛ｬ逧・↑繝・く繧ｹ繝亥・逅・さ繝槭Φ繝峨ｒ險ｱ蜿ｯ繝ｪ繧ｹ繝医↓霑ｽ蜉莠亥ｮ・

---

## 谺｡蝗槭い繝・・繝・・繝井ｺ亥ｮ・

- `executor.py`縺ｮ險ｱ蜿ｯ繧ｳ繝槭Φ繝峨Μ繧ｹ繝医↓`awk`, `sed`, `cut`縺ｪ縺ｩ繧定ｿｽ蜉
- 逶ｮ讓吶Μ繧ｻ繝・ヨ讖溯・縺ｮ霑ｽ蜉
- LINE Bot SDK v3縺ｸ縺ｮ遘ｻ陦・
- 繧医ｊ隧ｳ邏ｰ縺ｪ螳溯｡後Ο繧ｰ・医さ繝槭Φ繝牙・蜉帙・荳驛ｨ繧貞性繧√ｋ・・

---

## v2.0縺九ｉ縺ｮ螟画峩螻･豁ｴ

- **v2.0**: LINE Bot閾ｪ蜍戊ｵｷ蜍輔．iscord騾夂衍隧ｳ邏ｰ蛹悶´INE繧ｳ繝槭Φ繝牙女菫｡讖溯・
- **v2.1**: 辟｡髯舌Ν繝ｼ繝怜撫鬘御ｿｮ豁｣縲∬ｵｷ蜍暮夂衍驥崎､・亟豁｢
- **v2.2**: LINE繧ｳ繝槭Φ繝芽ｪｭ縺ｿ蜿悶ｊ繧ｨ繝ｩ繝ｼ菫ｮ豁｣・・son繝｢繧ｸ繝･繝ｼ繝ｫ繧､繝ｳ繝昴・繝郁ｿｽ蜉・・
