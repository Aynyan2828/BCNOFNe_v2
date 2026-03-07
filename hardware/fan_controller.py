#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
shipOS ファン制御モジュール (GPIO対応)
RPi-LGPIO 等を利用してPWM制御
"""
import os
import logging
import time

logger = logging.getLogger(__name__)

class FanController:
    """ファン制御ダミー (ハードウェア環境に合わせて実装)"""
    def __init__(self, pin: int = 14, enable_warnings: bool = True):
        self.pin = pin
        self.enable_warnings = enable_warnings
        self.last_temp = 0.0
        logger.info(f"FanController initialized on GPIO {pin}")

    def update(self) -> dict:
        """CPU温度を取得してファン速度を調整 (現状は情報取得のみ)"""
        try:
            with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                temp = float(f.read().strip()) / 1000.0
            self.last_temp = temp
            return {"temperature": temp, "fan_speed": 0, "warning_sent": temp > 75}
        except Exception:
            return {"temperature": 0.0, "fan_speed": 0, "warning_sent": False}

    def cleanup(self):
        logger.info("FanController cleanup")
