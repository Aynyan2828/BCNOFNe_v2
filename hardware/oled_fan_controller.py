#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
shipOS OLED・ファン制御統合モジュール (決定版)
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
    "STORM":       "STORM",
    "EMERGENCY":   "EMERGNCY",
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
        
        # 初期状態を設定
        if not os.path.exists(os.path.dirname(self.SHIP_MODE_FILE)):
            os.makedirs(os.path.dirname(self.SHIP_MODE_FILE), exist_ok=True)

    def start(self):
        """バックグラウンドで更新ループを開始"""
        if self.running: return
        self.running = True
        self._thread = threading.Thread(target=self._update_loop, daemon=True)
        self._thread.start()
        logger.info("[OLEDFan] Background loop started.")

    def set_running(self, running: bool):
        """main.py からの互換性のためのメソッド"""
        if running:
            self.start()
        else:
            self.running = False

    def update_status(self, **kwargs):
        """外部から状態を直接更新するための口"""
        if "state" in kwargs: self.ai_status = str(kwargs["state"]).upper()
        if "goal" in kwargs: self.ai_goal = str(kwargs["goal"])
        if "mode" in kwargs: self.ship_mode = str(kwargs["mode"])

    def _update_loop(self):
        """0.1秒間隔で表示を更新し続ける"""
        while self.running:
            try:
                # 1. 状態読み込み
                self._load_state_from_files()
                # 2. IP取得 (60秒間隔)
                if self.scroll_offset % 600 == 0:
                    self._update_ips()
                # 3. 再描画
                self._render()
                
                self.scroll_offset += 1
                time.sleep(0.1)
            except Exception as e:
                # ループを止めない
                time.sleep(1)

    def _load_state_from_files(self):
        """ファイルを読み取って状態を同期"""
        try:
            if os.path.exists(self.AI_STATE_FILE):
                with open(self.AI_STATE_FILE, "r") as f:
                    data = json.load(f)
                    self.ai_status = data.get("ai_status", self.ai_status).upper()
                    self.ai_goal = data.get("goal", self.ai_goal)
            
            if os.path.exists(self.SHIP_MODE_FILE):
                with open(self.SHIP_MODE_FILE, "r") as f:
                    data = json.load(f)
                    self.ship_mode = data.get("mode", self.ship_mode)
        except:
            pass

    def _update_ips(self):
        """LAN/TS IPの取得"""
        try:
            # LAN IP
            cmd = "hostname -I | awk '{print $1}'"
            res = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=2)
            self.ip_lan = res.stdout.strip() or "OFFLINE"
            # Tailscale (もしあれば)
            if os.path.exists("/usr/bin/tailscale"):
                res_ts = subprocess.run(["tailscale", "ip", "-4"], capture_output=True, text=True, timeout=2)
                self.ip_ts = res_ts.stdout.strip() if res_ts.returncode == 0 else "OFFLINE"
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
        cpu_p = self._get_cpu_usage()
        line3 = f"TEMP:{fan_data['temperature']:.0f}C CPU:{cpu_p}%"
        
        # 4行目: AIの状態
        line4 = f"AI: {self.ai_status} [HYB]"
        # 5行目: IP (スクロール)
        line5 = self._scroll(f"LAN:{self.ip_lan} TS:{self.ip_ts}")

        self.oled.render_lines([line1, line2, line3, line4, line5])

    def _get_cpu_usage(self) -> int:
        try:
            import psutil
            return int(psutil.cpu_percent())
        except:
            return 0

    def cleanup(self):
        self.running = False
        self.oled.clear()
        self.fan.cleanup()
