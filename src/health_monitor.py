��#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
��q�7�;S�0]~k�g~y�]~b�]~]Na0
7��0�\6�c����0+ !�p���x�]~l�]~6T���d����0+ >�YM�]~k�]~|�]~�0E0]~s�g~p�
"""

import os
import subprocess
import time
import json
import psutil
from datetime import datetime
from typing import Dict, List, Optional, Any
from pathlib import Path


class HealthStatus:
    OK = "OK"
    WARN = "WARN"
    CRITICAL = "CRITICAL"
    UNKNOWN = "UNKNOWN"


class HealthCheck:
    """߆�S(c]~"I0]~�0Q0��HQ�h"""
    def __init__(self, name: str, status: str, value: Any, message: str = ""):
        self.name = name
        self.status = status
        self.value = value
        self.message = message
        self.timestamp = datetime.now().isoformat()


class HealthMonitor:
    """��q�7�;S�0]~k�g~y�]~b�]~]Na0"""
    
    HISTORY_FILE = "/home/pi/autonomous_ai/state/health_history.jsonl"
    
    def __init__(self):
        self.last_results: List[HealthCheck] = []
        self.ai_heartbeat: float = time.time()
        os.makedirs(os.path.dirname(self.HISTORY_FILE), exist_ok=True)
    
    def update_heartbeat(self):
        """AI]~k�]~|�]~�R�0]~
N�0]~;S�0]~|�]~;SR�V�t�A�p�"""
        self.ai_heartbeat = time.time()
    
    # ===== ߆�S(c]~"I0]~�0Q0 =====
    
    def check_cpu_temp(self) -> HealthCheck:
        try:
            with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                temp = float(f.read().strip()) / 1000.0
            if temp >= 80:
                return HealthCheck("CPU��i��f�", HealthStatus.CRITICAL, temp, f"{temp:.1f}���0
�q��z�S��n|��0)
            elif temp >= 70:
                return HealthCheck("CPU��i��f�", HealthStatus.WARN, temp, f"{temp:.1f}���0.��Ox�i�U�h���0)
            return HealthCheck("CPU��i��f�", HealthStatus.OK, temp, f"{temp:.1f}���0A�c���x�")
        except Exception:
            return HealthCheck("CPU��i��f�", HealthStatus.UNKNOWN, 0, "?���~��]x��i�^")
    
    def check_ram(self) -> HealthCheck:
        try:
            mem = psutil.virtual_memory()
            if mem.percent >= 90:
                return HealthCheck("RAM", HealthStatus.CRITICAL, mem.percent, f"{mem.percent:.1f}% >�|��k��0�0)
            elif mem.percent >= 80:
                return HealthCheck("RAM", HealthStatus.WARN, mem.percent, f"{mem.percent:.1f}% U�h���0)
            return HealthCheck("RAM", HealthStatus.OK, mem.percent, f"{mem.percent:.1f}% A�c���x�")
        except Exception:
            return HealthCheck("RAM", HealthStatus.UNKNOWN, 0, "?���~��]x��i�^")
    
    def check_disk(self, path: str = "/", name: str = "SSD") -> HealthCheck:
        try:
            usage = psutil.disk_usage(path)
            pct = usage.percent
            if pct >= 90:
                return HealthCheck(name, HealthStatus.CRITICAL, pct, f"{pct:.1f}% ��y�e��W�|��k��0�0)
            elif pct >= 80:
                return HealthCheck(name, HealthStatus.WARN, pct, f"{pct:.1f}% U�h���0)
            return HealthCheck(name, HealthStatus.OK, pct, f"{pct:.1f}% A�c���x�")
        except Exception:
            return HealthCheck(name, HealthStatus.UNKNOWN, 0, "?���~��]x��i�^")
    
    def check_hdd_mount(self) -> HealthCheck:
        hdd_path = "/mnt/hdd/archive"
        if os.path.ismount("/mnt/hdd") or os.path.exists(hdd_path):
            try:
                usage = psutil.disk_usage(hdd_path)
                return HealthCheck("HDD", HealthStatus.OK, usage.percent, f"]~�iH0]~s�]~�Wx��0{usage.percent:.1f}%")
            except Exception:
                return HealthCheck("HDD", HealthStatus.WARN, 0, "]~�iH0]~s�]~�Wx�;S�%:~�_D0g~o�g~{�g~y�s��i�^")
        return HealthCheck("HDD", HealthStatus.CRITICAL, 0, "[�j�]~�iH0]~s�]~(�|��0)
    
    def check_network(self) -> HealthCheck:
        try:
            result = subprocess.run(
                ["ping", "-c", "1", "-W", "3", "8.8.8.8"],
                capture_output=True, timeout=5
            )
            if result.returncode == 0:
                return HealthCheck("]~*��0]~;S�]~|�g~o�", HealthStatus.OK, True, "�e����Xm�c���x�")
            return HealthCheck("]~*��0]~;S�]~|�g~o�", HealthStatus.WARN, False, ""��am��e�!:~�0)
        except Exception:
            return HealthCheck("]~*��0]~;S�]~|�g~o�", HealthStatus.WARN, False, "]~"I0]~�0Q0��q�(��0)
    
    def check_ai_loop(self) -> HealthCheck:
        elapsed = time.time() - self.ai_heartbeat
        if elapsed > 300:  # 5���0{�e�s�T�%?��i��0
            return HealthCheck("AI]~k�]~|�]~�0, HealthStatus.CRITICAL, elapsed, f"{elapsed:.0f}X�$X%"��am���|��0)
        elif elapsed > 120:
            return HealthCheck("AI]~k�]~|�]~�0, HealthStatus.WARN, elapsed, f"{elapsed:.0f}X�$Xu��x!")
        return HealthCheck("AI]~k�]~|�]~�0, HealthStatus.OK, elapsed, "A�c���x�^�|���0)
    
    def check_service(self, service: str = "autonomous-ai") -> HealthCheck:
        try:
            result = subprocess.run(
                ["systemctl", "is-active", service],
                capture_output=True, text=True, timeout=5
            )
            status = result.stdout.strip()
            if status == "active":
                return HealthCheck(f"g~u�]~|�]~��[0({service})", HealthStatus.OK, status, "^�|��:Xx�m�")
            return HealthCheck(f"g~u�]~|�]~��[0({service})", HealthStatus.CRITICAL, status, f"�v����0 {status}")
        except Exception:
            return HealthCheck(f"g~u�]~|�]~��[0({service})", HealthStatus.UNKNOWN, "", "R�z���:Xx��i�^")
    
    # ===== ��q�7�;S�0g~g�]~�0Q0 =====
    
    def run_all_checks(self) -> List[HealthCheck]:
        """�h�]~"I0]~�0Q0g~��n��na��0""
        checks = [
            self.check_cpu_temp(),
            self.check_ram(),
            self.check_disk("/", "SSD"),
            self.check_hdd_mount(),
            self.check_network(),
            self.check_ai_loop(),
            self.check_service(),
        ]
        self.last_results = checks
        self._record(checks)
        return checks
    
    def get_overall_status(self) -> str:
        """�h�􃙅[0]~�0�0g~�g~y�g~���S��0""
        if not self.last_results:
            return HealthStatus.UNKNOWN
        statuses = [c.status for c in self.last_results]
        if HealthStatus.CRITICAL in statuses:
            return HealthStatus.CRITICAL
        if HealthStatus.WARN in statuses:
            return HealthStatus.WARN
        return HealthStatus.OK
    
    def get_summary(self) -> str:
        """�v���]NW0]~�i�]~|�A��0m�`�0"""
        if not self.last_results:
            self.run_all_checks()
        
        lines = []
        for c in self.last_results:
            icon = {"OK": "^��l", "WARN": "^��l", "CRITICAL": "^ॕ"}.get(c.status, "{j�")
            lines.append(f"{icon} {c.name}: {c.message}")
        return "\n".join(lines)
    
    def get_alerts(self) -> List[HealthCheck]:
        """WARN/CRITICAL :~n�]~"I0]~�0Q0:~��:~L���e&"""
        return [c for c in self.last_results if c.status in (HealthStatus.WARN, HealthStatus.CRITICAL)]
    
    def _record(self, checks: List[HealthCheck]):
        """��e�A�t���,Px�"""
        try:
            with open(self.HISTORY_FILE, 'a', encoding='utf-8') as f:
                f.write(json.dumps({
                    "timestamp": datetime.now().isoformat(),
                    "checks": [{
                        "name": c.name, "status": c.status,
                        "value": c.value, "message": c.message
                    } for c in checks]
                }, ensure_ascii=False) + "\n")
        except Exception:
            pass
