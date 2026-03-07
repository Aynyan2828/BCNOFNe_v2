��#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
shipOS OLED g~y�]~�0�0g~�g~y�g~s�]~s�]~;S�]~|�]~i� v2.0 �z�0U�b����l�0]~�0�]~�0�0ڏ�0

f�h�I�z�]~l�g~d�g~b�g~f�]~�0
  f��0-3: ?�s��z��w�f�g~y�g~o�]~m�]~|�]~k�]~�0�]~�0�0�0�Ws�b����l�0�0�0
         shipOS: SAIL >===>  DEST: DYOR_ISLAND  AI: (`-w-')
  f��0:   W�z���
Ya�h�I�z� TEMP:45C DISK:32%
  f��0:   ?�s��z��w�f�]~�0�]~�0�0 LAN: 192.168.x.x  TS: 100.x.x.x
"""

import os
import time
import subprocess
import threading
import logging
from typing import Dict, Optional

# OLEDDisplay]~�\�g~d�]~�R�g~d�]~s�]~4f�0]~�0
try:
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'hardware'))
    from oled_display import OLEDDisplay
    OLED_DRIVER_AVAILABLE = True
except ImportError:
    OLED_DRIVER_AVAILABLE = False

logger = logging.getLogger(__name__)


class OLEDStatus:
    """shipOS OLED g~y�]~�0�0g~�g~y�g~s�]~s�]~;S�]~|�]~i� v2.0 �z�0U�b�]~�0�]~�0�0ڏ�0""

    # M�w���Xn�u���0
    STAGE_INIT = "INIT"
    STAGE_LOAD = "LOAD"
    STAGE_DIAG = "DIAG"
    STAGE_READY = "READY"
    STAGE_RUNNING = "RUNNING"

    # ]~�0�]~�0�0��m����0
    SCROLL_SPEED = 0.20       # X��0g~y�]~�0�0]~�0
    TELOP_PADDING = "   "     # ]~�0�]~�0�0⚙��0]~�0E0]~s�g~p�
    MAX_CHARS = 21            # 1f��_�0[����g�f�h�I�z�A��0m��sq

    def __init__(self):
        self.current_stage = self.STAGE_INIT
        self._running = False
        self._scroll_thread = None

        # ]~�0�]~�0�0��0n�y��0�Nd�Y�:~]NI�V�t�A�p�?�o���}��0�0
        self._mode_line = "shipOS: SAIL >===>"     # f��0: W�z����0
        self._dest_telop = "DEST: NONE   "          # f��0: g~y�g~o�]~m�]~|�]~k�
        self._ai_telop = "AI: (-_-)   "             # f��0: g~y�g~o�]~m�]~|�]~k�
        self._hw_line = "TEMP:--C DISK:--%"         # f��0: W�z����0
        self._ip_telop = "LAN: ---.---.---.---  TS: OFFLINE   "  # f��0: g~y�g~o�]~m�]~|�]~k�
        
        # g~y�g~o�]~m�]~|�]~k�g~j�]~�]0]~�0�0
        self._dest_offset = 0
        self._ai_offset = 0
        self._ip_offset = 0
        
        # ]~m�]~�0Q0
        self._lock = threading.Lock()

        # OLEDDisplay]~�\�g~d�]~�R���i��h�
        if OLED_DRIVER_AVAILABLE:
            self.display = OLEDDisplay()
        else:
            self.display = None
            logger.warning("OLEDDisplay]~�\�g~d�]~��!:~�f|��xU^�z���p���0�]~|�]~O|��0)

    def _render(self, lines: list):
        """]~�\�g~d�]~CSu��jp:~g�f��_R�f�h�I�z�"""
        if self.display:
            self.display.render_lines(lines)
        else:
            print("\n" + "=" * 30)
            for line in lines:
                print(f"  {line}")
            print("=" * 30)

    # ====================
    # IP?���~��0
    # ====================
    def _get_lan_ip(self) -> str:
        """LAN IPg~b�]~�\�g~y�g~���S��f|��0ailscale 100.x.x.xg~^�R���S|��0""
        try:
            result = subprocess.run(
                ["hostname", "-I"],
                capture_output=True, text=True, timeout=3
            )
            ips = result.stdout.strip().split()
            # 100.x.x.x�0�0ailscale CGNAT�0�\�!IPv6g~^�R���0
            lan_ips = [ip for ip in ips if not ip.startswith("100.") and ":" not in ip]
            return lan_ips[0] if lan_ips else "---.---.---.---"
        except Exception:
            return "---.---.---.---"

    def _get_tailscale_ip(self) -> str:
        """Tailscale IPg~���S��0""
        try:
            result = subprocess.run(
                ["tailscale", "ip", "-4"],
                capture_output=True, text=True, timeout=3
            )
            ip = result.stdout.strip()
            return ip if ip else "OFFLINE"
        except Exception:
            return "OFFLINE"

    # ====================
    # ]~�0�]~�0�0��0n�y�V�t�A�p�
    # ====================
    def update_telop_content(
        self,
        mode_line: Optional[str] = None,
        dest_telop: Optional[str] = None,
        ai_telop: Optional[str] = None,
        hw_line: Optional[str] = None,
        ip_telop: Optional[str] = None
    ):
        """
        ]~�0�]~�0�0��0n�y�g~��d�Y�:~]NI�V�t�A�p�

        Args:
            mode_line: f��0 W�z���
Ya�h�I�z��0;S�]~|�]~�0ʕj�f��j�a��wQ|��0
            dest_telop: f��0 g~y�g~o�]~m�]~|�]~k��0���\��{T|��0
            ai_telop: f��0 g~y�g~o�]~m�]~|�]~k��0�0I�v���wQ|��0
            hw_line: f��0 W�z���2Y|��Wx�i��f�+]~�0E0g~y�g~o��0�0
            ip_telop: f��0 g~y�g~o�]~m�]~|�]~k��0�0P�0�0
        """
        with self._lock:
            if mode_line is not None:
                self._mode_line = mode_line
            if dest_telop is not None:
                self._dest_telop = dest_telop
            if ai_telop is not None:
                self._ai_telop = ai_telop
            if hw_line is not None:
                self._hw_line = hw_line
            if ip_telop is not None:
                self._ip_telop = ip_telop

    def update_from_ai_state(self):
        """AIState:~]NI���j���X�\A�p�"""
        try:
            from ai_state import get_state
            state = get_state()
            state._load()  # [��A�p�g~�[j�m�:~��|�:~�
            
            # CPU��i��f�?���~��0
            try:
                with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                    state.cpu_temp = float(f.read().strip()) / 1000.0
            except Exception:
                pass
            
            # ]~�0E0g~y�g~o����h����0�S��0
            try:
                import psutil
                disk = psutil.disk_usage("/")
                state.disk_percent = disk.percent
            except Exception:
                pass
            
            # IP?���~��0
            state.lan_ip = self._get_lan_ip()
            state.ts_ip = self._get_tailscale_ip()
            state.save()
            
            mode_name = state.get_mode_name()
            sail = state.get_sail()
            dest = state.goal if state.goal else "NONE"
            face = state.get_face()
            
            self.update_telop_content(
                mode_line=f"shipOS: {mode_name} {sail}",
                dest_telop=f"DEST: {dest}   ",
                ai_telop=f"AI: {face}   ",
                hw_line=state.build_hw_line(),
                ip_telop=state.build_ip_telop(),
            )
        except Exception as e:
            logger.error(f"AIStateV�t�A�p�g~h�]~i�]~|�: {e}")

    # ====================
    # U�b�]~�0�]~�0�0g~y�g~o�]~m�]~|�]~k�
    # ====================
    def _scroll_text(self, text: str, offset: int) -> str:
        """]~�0O0g~y�]~;SR�g~y�g~o�]~m�]~|�]~k�f�h�I�z�"""
        if len(text) <= self.MAX_CHARS:
            return text
        doubled = text + text
        start = offset % len(text)
        return doubled[start:start + self.MAX_CHARS]

    def _scroll_worker(self):
        """��i�0]~m�]~�0O0]~s�g~p�]~{�]~�0�]~�0�0g~y�g~o�]~m�]~|�]~k�]~o�]~|�g~k�]~|�"""
        refresh_counter = 0
        
        while self._running:
            try:
                with self._lock:
                    mode_text = self._mode_line
                    dest_text = self._dest_telop
                    ai_text = self._ai_telop
                    ip_text = self._ip_telop
                    hw_text = self._hw_line

                # f��0: W�z����X�]~|�]~��a�h�I�z�
                line1 = mode_text[:self.MAX_CHARS]

                # f��0: DESTg~y�g~o�]~m�]~|�]~k�
                line2 = self._scroll_text(dest_text, self._dest_offset)

                # f��0: AI�v���]N[0g~o�]~m�]~|�]~k�
                line3 = self._scroll_text(ai_text, self._ai_offset)

                # f��0: IPg~y�g~o�]~m�]~|�]~k�
                line5 = self._scroll_text(ip_text, self._ip_offset)

                #  ��Q$R
                lines = [line1, line2, line3, hw_text[:self.MAX_CHARS], line5]
                self._render(lines)

                # g~j�]~�]0]~�0�0V�t�A�p��0��a��0:~h�f��0:~n�:~�g~y�g~o�]~m�]~|�]~k��0�0
                if len(dest_text) > self.MAX_CHARS:
                    self._dest_offset += 1
                if len(ai_text) > self.MAX_CHARS:
                    self._ai_offset += 1
                if len(ip_text) > self.MAX_CHARS:
                    self._ip_offset += 1

                # ���X�`'��0�!AI�v���]N�!IPV�t�A�p��0�00X�uP�:~h��0�0
                refresh_counter += 1
                if refresh_counter >= int(30 / self.SCROLL_SPEED):
                    self.update_from_ai_state()
                    refresh_counter = 0

                time.sleep(self.SCROLL_SPEED)

            except Exception as e:
                logger.error(f"]~�0�]~�0�0g~h�]~i�]~|�: {e}")
                time.sleep(1)

    # ====================
    # M�w����0]~m�]~�0�0
    # ====================
    def show_startup_telop(self):
        """shipOSM�w����0]~m�]~�0�0"""
        frames = [
            ["", "  shipOS v4.0", "  BCNOFNe", "  Boot...", ""],
            ["=== BOOT ===", "  Engine:  CHECK", "  Comms:   CHECK", "  Storage: CHECK", "  Audio:   CHECK"],
        ]
        for frame in frames:
            self._render(frame)
            time.sleep(1.5)

    # ====================
    # ��j���q���z�A�m�
    # ====================
    def run_diagnostics(self) -> Dict[str, bool]:
        """M�w���X�Q��j���q���z�A�m�"""
        results = {}
        self.current_stage = self.STAGE_DIAG

        # 1) AI]~b�g~x�]~e�]~|�]~k�
        self._render(["[DIAG]", "AI modules..", "", "", ""])
        try:
            import agent_core  # noqa: F401
            import memory      # noqa: F401
            results["ai_modules"] = True
            self._render(["[DIAG]", "AI modules: OK", "", "", ""])
        except ImportError:
            results["ai_modules"] = False
            self._render(["[DIAG]", "AI modules: NG", "", "", ""])
        time.sleep(0.5)

        # 2) SSD
        from pathlib import Path
        ssd_path = Path("/home/pi/autonomous_ai")
        ssd_ok = ssd_path.exists() and os.access(str(ssd_path), os.W_OK)
        results["ssd"] = ssd_ok
        self._render(["[DIAG]", f"SSD: {'OK' if ssd_ok else 'NG'}", "", "", ""])
        time.sleep(0.3)

        # 3) HDD
        hdd_path = Path("/mnt/hdd/archive")
        hdd_ok = hdd_path.exists() and os.access(str(hdd_path), os.W_OK)
        results["hdd"] = hdd_ok
        self._render(["[DIAG]", f"HDD: {'OK' if hdd_ok else 'NOT MOUNT'}", "", "", ""])
        time.sleep(0.3)

        # 4) ]~*��0]~;S�]~|�g~o�
        lan_ip = self._get_lan_ip()
        net_ok = lan_ip != "---.---.---.---"
        results["network"] = net_ok
        self._render(["[DIAG]", f"NET: {'OK' if net_ok else 'NG'}", f"IP: {lan_ip}", "", ""])
        time.sleep(0.3)

        # ��HQ�hg~u�]~�i�]~|�
        ok_count = sum(1 for v in results.values() if v)
        total = len(results)
        self._render([
            "=== DIAG DONE ===",
            f"  {ok_count}/{total} passed",
            "",
            f"  IP: {lan_ip}",
            ""
        ])
        time.sleep(1)

        self.current_stage = self.STAGE_READY
        return results

    # ====================
    # ]~i�g~d�]~�W0g~d�g~o�]~k�
    # ====================
    def set_running(self):
        """Running?�u��1_�!X�{�f��0�z�0]~�0�]~�0�0��Sg��0""
        self.current_stage = self.STAGE_RUNNING
        self._running = True
        
        # ��OfS\AI�v���:S�\A�p�
        self.update_from_ai_state()
        
        # ]~�0�]~�0�0g~y�]~l�]~�0�0��Sg��0
        self._scroll_thread = threading.Thread(
            target=self._scroll_worker, daemon=True
        )
        self._scroll_thread.start()
        logger.info("OLED: ]~�0�]~�0�0]~b�]~|�]~�\0M�w���0)

    def show_shutdown(self):
        """g~w�]~c�]~�0�0]~�g~f�]~s�f�h�I�z�"""
        self._running = False
        time.sleep(0.3)  # g~y�g~o�]~m�]~|�]~k�g~y�]~l�]~�0�0ۆ�am�b�g~��~��0�%
        self._render([
            "", "  shipOS", "  Shutdown...", "  See you,", "  Master"
        ])
        time.sleep(2)
        self.clear()

    def stop(self):
        """ۆ�am�b�"""
        self._running = False
        self.show_shutdown()

    def clear(self):
        """�{��b�g~o�]~j�g~b�"""
        if self.display:
            self.display.clear()

    # ]~l�g~l�g~w�]~|���HT�
    def update_display(self, goal: str = "", state: str = "IDLE", task: str = ""):
        """]~l�g~l�g~w�]~|���HT�: ]~�0�]~�0�0��0n�y�g~HT�\A�p�"""
        try:
            from ai_state import get_state
            ai = get_state()
            ai.goal = goal
            ai.save()
            self.update_from_ai_state()
        except Exception:
            pass


# ]~�0[0]~��Qu
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    oled = OLEDStatus()

    print("=== M�w����0]~m�]~�0�0 ===")
    oled.show_startup_telop()

    print("\n=== ��j���q���z�A�m� ===")
    results = oled.run_diagnostics()
    for k, v in results.items():
        print(f"  {k}: {'OK' if v else 'FAIL'}")

    print("\n=== ]~�0�]~�0�0]~b�]~|�]~�0===")
    oled.set_running()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        oled.stop()
