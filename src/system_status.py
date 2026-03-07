#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
g~w�g~y�]~�0��v����sj�m�:~�s����]~b�g~x�]~e�]~|�]~k�
F15�|�s�:S�Q:~k�CPU��i��f�2~"�]~b�]~j�2~"�0g~c�g~y�g~o����h����0m��\R���s���p�:~g�c�q�;��0
"""

import os
import subprocess
import psutil
import logging
from typing import Optional

logger = logging.getLogger(__name__)


def get_system_status_text() -> str:
    """
    g~w�g~y�]~�0��v���]NR�aynyan?�c����:~n�]~�0O0g~y�]~;S0��n�0
    
    Returns:
        ��m�:~�s�����h�]~�0O0g~y�]~�0
    """
    parts = []
    
    # CPU��i��f�
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            temp = float(f.read().strip()) / 1000.0
        if temp >= 75:
            parts.append(f"g~�0�0:~�0|��PU��i��f�:~��temp:.0f}�f�g~�0`"g~]N�%:~a�g~�0��:~i��0"�0g~�0 �:~�nZ:~�_H�:~]NH�")
        elif temp >= 65:
            parts.append(f"CPU��i��f�:~o�{temp:.0f}�f�2~�0�%g~�0���i�g~"D�:~�N�!2~"*":~����g�s��Nd�k�")
        else:
            parts.append(f"CPU��i��f�:~o�{temp:.0f}�f�2~�0�%g~���%g~�}�uTc��D�:~�NS���Yr��0 �:~f�")
    except Exception:
        parts.append("CPU��i��f�:~o�?���~��R0:~*�S�:~]N�%:~�n�f�:~�eA�g~�0)
    
    # CPU���h����0
    try:
        cpu_pct = psutil.cpu_percent(interval=0.5)
        if cpu_pct >= 80:
            parts.append(f"CPU���h����0cpu_pct:.0f}%�0"�%g~�0�%:~h�"�6T �:~6T!g~]N�g~�0)
        elif cpu_pct >= 50:
            parts.append(f"CPU���h����0�0{cpu_pct:.0f}%2~�0��'Y|�u�:~c�:~h�g~]NH�")
        else:
            parts.append(f"CPU���h����0�0{cpu_pct:.0f}%:~g��uTc��`"g~�0)
    except Exception:
        pass
    
    # ]~a�]~b�]~j�
    try:
        mem = psutil.virtual_memory()
        if mem.percent >= 85:
            parts.append(f"]~a�]~b�]~j�:~o�{mem.percent:.0f}%:~g�:~a�g~�0�%:~h�g~m�]~�0�")
        else:
            parts.append(f"]~a�]~b�]~j�:~o�{mem.percent:.0f}%:~g�`��Wa��_�!:~�0)
    except Exception:
        pass
    
    # ]~�0E0g~y�g~o��0�0SD / HDD�0�0
    try:
        ssd = psutil.disk_usage("/")
        if ssd.percent >= 85:
            parts.append(f"SSD:~��ssd.percent:.0f}%�05"}��0 �:~�nZ:~�_H�:~]NH�")
        else:
            parts.append(f"SSD:~o�{ssd.percent:.0f}%:~g�:~~�:~���uTc��0)
    except Exception:
        pass
    
    try:
        if os.path.ismount("/mnt/hdd") or os.path.exists("/mnt/hdd/archive"):
            hdd = psutil.disk_usage("/mnt/hdd")
            parts.append(f"HDD:~o�{hdd.percent:.0f}%")
        else:
            parts.append("HDD:~o�]~�iH0]~s�]~;S�g~�_�!g~�\S�")
    except Exception:
        pass
    
    # ]~*��0]~;S�]~|�g~o�
    try:
        r = subprocess.run(
            ["ping", "-c", "1", "-W", "2", "8.8.8.8"],
            capture_output=True, timeout=5
        )
        if r.returncode == 0:
            parts.append("]~*��0]~;S�0:~d�:~j�:~�_�%:~h�g~]NH�")
        else:
            parts.append("]~*��0]~;S2 s��in�Yrn��X)":~�n��zf�")
    except Exception:
        parts.append("]~*��0]~��b�z���*�0:~*�S�:~]N�%:~�0)
    
    return "2~�0.join(parts) + "2~�0{�e�s���"��q�;�T�u��0O�g~GY|��0
