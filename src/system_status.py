#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
g~wg~y]~0vsjm:~s]~bg~x]~e]~|]~k
F15|s:SQ:~kCPUif2~"]~b]~j2~"0g~cg~yg~oh0m\Rsp:~gcq;0
"""

import os
import subprocess
import psutil
import logging
from typing import Optional

logger = logging.getLogger(__name__)


def get_system_status_text() -> str:
    """
    g~wg~y]~0v]NRaynyan?c:~n]~0O0g~y]~;S0n0
    
    Returns:
        m:~sh]~0O0g~y]~0
    """
    parts = []
    
    # CPUif
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            temp = float(f.read().strip()) / 1000.0
        if temp >= 75:
            parts.append(f"g~00:~0|PUif:~temp:.0f}fg~0`"g~]N%:~ag~0:~i0"0g~0 :~nZ:~_H:~]NH")
        elif temp >= 65:
            parts.append(f"CPUif:~o{temp:.0f}f2~0%g~0ig~"D:~N!2~"*":~gsNdk")
        else:
            parts.append(f"CPUif:~o{temp:.0f}f2~0%g~%g~}uTcD:~NSYr0 :~f")
    except Exception:
        parts.append("CPUif:~o?~R0:~*S:~]N%:~nf:~eAg~0)
    
    # CPUh0
    try:
        cpu_pct = psutil.cpu_percent(interval=0.5)
        if cpu_pct >= 80:
            parts.append(f"CPUh0cpu_pct:.0f}%0"%g~0%:~h"6T :~6T!g~]Ng~0)
        elif cpu_pct >= 50:
            parts.append(f"CPUh00{cpu_pct:.0f}%2~0'Y|u:~c:~hg~]NH")
        else:
            parts.append(f"CPUh00{cpu_pct:.0f}%:~guTc`"g~0)
    except Exception:
        pass
    
    # ]~a]~b]~j
    try:
        mem = psutil.virtual_memory()
        if mem.percent >= 85:
            parts.append(f"]~a]~b]~j:~o{mem.percent:.0f}%:~g:~ag~0%:~hg~m]~0")
        else:
            parts.append(f"]~a]~b]~j:~o{mem.percent:.0f}%:~g`Wa_!:~0)
    except Exception:
        pass
    
    # ]~0E0g~yg~o00SD / HDD00
    try:
        ssd = psutil.disk_usage("/")
        if ssd.percent >= 85:
            parts.append(f"SSD:~ssd.percent:.0f}%05"}0 :~nZ:~_H:~]NH")
        else:
            parts.append(f"SSD:~o{ssd.percent:.0f}%:~g:~~:~uTc0)
    except Exception:
        pass
    
    try:
        if os.path.ismount("/mnt/hdd") or os.path.exists("/mnt/hdd/archive"):
            hdd = psutil.disk_usage("/mnt/hdd")
            parts.append(f"HDD:~o{hdd.percent:.0f}%")
        else:
            parts.append("HDD:~o]~iH0]~s]~;Sg~_!g~\S")
    except Exception:
        pass
    
    # ]~*0]~;S]~|g~o
    try:
        r = subprocess.run(
            ["ping", "-c", "1", "-W", "2", "8.8.8.8"],
            capture_output=True, timeout=5
        )
        if r.returncode == 0:
            parts.append("]~*0]~;S0:~d:~j:~_%:~hg~]NH")
        else:
            parts.append("]~*0]~;S2 sinYrnX)":~nzf")
    except Exception:
        parts.append("]~*0]~bz*0:~*S:~]N%:~0)
    
    return "2~0.join(parts) + "2~0{es"q;Tu0Og~GY|0
