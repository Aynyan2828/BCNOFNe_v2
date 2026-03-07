#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
shipOS OLED・ファン制御統合モジュール (Docker対応版)
- 航海用語ベースの5行表示 (SAIL, PORT, DOCK etc)
- IPアドレスの自動スクロール表示
- ネットワーク疎通・システムリソース監視
"""

import os
import json
import time
import logging
import socket
import subprocess
import threading
from typing import Optional, List
from hardware.oled_display import OLEDDisplay
from hardware.fan_controller import FanController

logger = logging.getLogger(__name__)

# shipOS モード表示マッピング（航海用語）
SHIP_MODE_DISPLAY = {
    "autonomous":  "SAIL",    # 自律航海
    "user_first":  "PORT",    # 入港待機
    "maintenance": "DOCK",    # ドック入り
    "power_save":  "ANCHOR",  # 停泊
    "safe":        "SOS",     # 救難信号
}

class OLEDFanController:
    """shipOS OLED・ファン制御統合クラス"""
    
    # 状態共有ファイル (Shared Volume /data)
    AI_STATE_FILE = "/data/cache/shipos_ai_state.json"
    SHIP_MODE_FILE = "/data/state/ship_mode.json"

    def __init__(self):
        self.oled = OLEDDisplay()
        self.fan = FanController()
        
        # 内部状態
        self.ai_status = "IDLE"
        self.ai_goal = "Standby"
        self.ship_mode = "autonomous"
        self.ip_lan = "---.---.---.---"
        self.ip_ts = "OFFLINE"
        
        self.scroll_offset = 0
        self.running = False
        self._thread = None

    def start(self):
        """バックグラウンドで更新ループを開始"""
        if self.running: return
        self.running = True
        self._thread = threading.Thread(target=self._update_loop, daemon=True)
        self._thread.start()
        logger.info("OLEDFanController background loop started.")

    def _update_loop(self):
        """0.1秒間隔で表示を更新し続ける"""
        while self.running:
            try:
                # 1. 状態読み込み
                self._load_state()
                # 2. IP取得 (1分間隔)
                if self.scroll_offset % 600 == 0:
                    self._update_ips()
                # 3. 再描画
                self._render()
                
                self.scroll_offset += 1
                time.sleep(0.1)
            except Exception as e:
                logger.error(f"OLED loop error: {e}")
                time.sleep(1)

    def _load_state(self):
        """ファイルを読み取って状態を更新"""
        try:
            if os.path.exists(self.AI_STATE_FILE):
                with open(self.AI_STATE_FILE, "r") as f:
                    data = json.load(f)
                    self.ai_status = data.get("ai_status", "IDLE").upper()
                    self.ai_goal = data.get("goal", "Standby")
            
            if os.path.exists(self.SHIP_MODE_FILE):
                with open(self.SHIP_MODE_FILE, "r") as f:
                    data = json.load(f)
                    self.ship_mode = data.get("mode", "autonomous")
        except:
            pass

    def _update_ips(self):
        """LAN/TS IPの取得"""
        try:
            # LAN IP
            cmd = "hostname -I | awk '{print $1}'"
            self.ip_lan = subprocess.check_output(cmd, shell=True).decode().strip() or "OFFLINE"
            # Tailscale (あれば)
            if os.path.exists("/usr/bin/tailscale"):
                cmd_ts = "tailscale ip -4"
                self.ip_ts = subprocess.check_output(cmd_ts, shell=True).decode().strip() or "OFFLINE"
        except:
            pass

    def _scroll(self, text: str, length: int = 21) -> str:
        """テキストをスクロールさせる"""
        if len(text) <= length:
            return text.ljust(length)
        padded = text + "   "
        idx = self.scroll_offset % len(padded)
        return (padded[idx:] + padded[:idx])[:length]

    def _render(self):
        """5行表示を生成してOLEDに転送"""
        mode_str = SHIP_MODE_DISPLAY.get(self.ship_mode, "SAIL")
        
        # 1行目: モードと船名
        line1 = f"shipOS: {mode_str} >===>"
        # 2行目: AI目標 (スクロール)
        line2 = self._scroll(f"DEST: {self.ai_goal}")
        # 3行目: システム情報
        fan_data = self.fan.update()
        line3 = f"TEMP:{fan_data['temperature']:.0f}C CPU:{psutil_cpu_percent()}%"
        # 4行目: AIの状態
        line4 = f"AI: {self.ai_status} [HYB]"
        # 5行目: IP (スクロール)
        line5 = self._scroll(f"LAN:{self.ip_lan} TS:{self.ip_ts}")

        self.oled.render_lines([line1, line2, line3, line4, line5])

def psutil_cpu_percent():
    try:
        import psutil
        return int(psutil.cpu_percent())
    except:
        return 0
