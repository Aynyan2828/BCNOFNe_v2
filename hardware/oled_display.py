#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OLED表示ドライバ (luma.oled版)
SSD1306 I2C OLEDの制御を担当
"""

import logging
from typing import List
from PIL import Image, ImageDraw, ImageFont

# 依存ライブラリのインポート
try:
    from luma.core.interface.serial import i2c
    from luma.oled.device import ssd1306
    from luma.core.render import canvas
    OLED_AVAILABLE = True
except (ImportError, ModuleNotFoundError):
    OLED_AVAILABLE = False

logger = logging.getLogger(__name__)

class OLEDDisplay:
    """SSD1306 OLEDディスプレイ 表示ドライバ"""

    WIDTH = 128
    HEIGHT = 64
    MAX_CHARS_PER_LINE = 21

    def __init__(self, i2c_address: int = 0x3C):
        self.serial = None
        self.device = None
        self.available = False
        self.font = self._load_font()

        if OLED_AVAILABLE:
            try:
                # I2Cポート1を指定 (Raspberry Piの標準)
                self.serial = i2c(port=1, address=i2c_address)
                self.device = ssd1306(self.serial)
                self.device.clear()
                self.available = True
                logger.info("OLEDドライバ(luma.oled)初期化完了")
            except Exception as e:
                logger.error(f"OLED初期化エラー: {e}")
                self.available = False
        else:
            logger.warning("luma.oledライブラリ未インストール (FALLBACK MODE)")

    def _load_font(self):
        """フォントをロード"""
        # Dockerfileでインストールされている美咲フォントなどを利用
        candidates = [
            "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",
            "/usr/share/fonts/misaki/misaki_gothic.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        ]
        for path in candidates:
            try:
                import os
                if os.path.exists(path):
                    return ImageFont.truetype(path, 10)
            except:
                continue
        return ImageFont.load_default()

    def is_available(self) -> bool:
        return self.available and self.device is not None

    def clear(self):
        if self.device:
            self.device.clear()

    def render_lines(self, lines: List[str]):
        """最大5行のテキストを描画して転送"""
        if not self.is_available():
            # コンソール出力 (デバッグ用)
            print("\n" + "=" * 30)
            for line in lines:
                print(f"  {line}")
            print("=" * 30)
            return

        try:
            with canvas(self.device) as draw:
                for i, line in enumerate(lines[:5]):
                    draw.text((0, i * 12), line, font=self.font, fill="white")
        except Exception as e:
            logger.error(f"OLED描画失敗: {e}")

    def show_message(self, message: str, duration: float = 2.0):
        lines = message.split('\n')
        self.render_lines(lines)
        import time
        time.sleep(duration)

    def show_shutdown(self):
        self.render_lines(["", "  BCNOFNe", "  Shutdown...", "  See you,", "  Master"])
        import time
        time.sleep(2)
        self.clear()
