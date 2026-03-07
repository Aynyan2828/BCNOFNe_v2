#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
システム状態読み上げモジュール
Docker環境対応版: /host_root /host_hdd を参照
"""

import os
import subprocess
import psutil
import logging
from typing import Optional

logger = logging.getLogger(__name__)

def get_system_status_text() -> str:
    """システム状態をaynyan口調のテキストで生成"""
    parts = []
    
    # 1. CPU温度 (ホストの /sys がマウントされているか privilegedモード前提)
    try:
        if os.path.exists("/sys/class/thermal/thermal_zone0/temp"):
            with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                temp = float(f.read().strip()) / 1000.0
            if temp >= 70:
                parts.append(f"CPU温度は{temp:.0f}度。ちょい熱めやけん気をつけて")
            else:
                parts.append(f"CPU温度は{temp:.0f}度。調子よかよ")
        else:
            parts.append("CPU温度は取得できんかった")
    except Exception:
        pass
    
    # 2. メモリ
    try:
        mem = psutil.virtual_memory()
        parts.append(f"メモリは{mem.percent:.0f}%使っとるよ")
    except Exception:
        pass
    
    # 3. ストレージ (SSD / HDD)
    # ホストのルート (/) は /host_root にマウントされている前提
    try:
        ssd_path = "/host_root" if os.path.exists("/host_root") else "/"
        ssd = psutil.disk_usage(ssd_path)
        parts.append(f"SSDは{ssd.percent:.0f}%")
        
        hdd_path = "/host_hdd" if os.path.exists("/host_hdd") else "/mnt/hdd"
        # HDDがマウントされているかチェック。空でないか判定。
        if os.path.exists(hdd_path) and len(os.listdir(hdd_path)) > 0:
            hdd = psutil.disk_usage(hdd_path)
            parts.append(f"HDDもバッチリ、{hdd.percent:.0f}%使っとる")
        else:
            parts.append("HDDは認識されとらんみたい")
    except Exception as e:
        logger.error(f"Storage info diag failed: {e}")
        parts.append("ストレージの状態がわからんかった、ごめん")
    
    # 4. ネットワーク (HTTPリクエストで判定)
    try:
        import requests
        res = requests.get("https://google.com", timeout=3)
        if res.status_code == 200:
            parts.append("ネットもつながっとるよ。安心し")
        else:
            parts.append("ネットの反応がちょっと遅かかも")
    except Exception:
        parts.append("ネットが繋がっとらんごたぁ。確認して")
    
    return "。".join(parts) + "。以上、報告終わり！"
