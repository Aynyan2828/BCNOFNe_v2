#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
�e�	�^�g~y�]~��0�0�0SB]~�iQ0]~m�]~�N�0]~O|��0
evdev:~g�g~m�]~|�g~d�]~6T�]~;SR����aM�:~�R�%"udio_manager:~x�>�YM�
"""

import os
import time
import logging
import threading
from typing import Callable, Dict, Optional

logger = logging.getLogger(__name__)

try:
    import evdev
    from evdev import InputDevice, categorize, ecodes
    EVDEV_AVAILABLE = True
except ImportError:
    EVDEV_AVAILABLE = False
    logger.warning("evdev:~�h�`g~d�]~s�g~y�]~;S�0]~k��0�0ip install evdev�0�0)


# g~b�g~o�g~w�]~g�]~s���Y~�i�
class Action:
    TALK_PRESS = "talk_press"
    TALK_RELEASE = "talk_release"
    MONOLOGUE_TOGGLE = "monologue_toggle"
    STATUS_READ = "status_read"
    LOGBOOK = "logbook"
    EMERGENCY_STOP = "emergency_stop"
    VOLUME_UP = "volume_up"
    VOLUME_DOWN = "volume_down"


class InputListener:
    """USB]~�iQ0]~m�]~�N�0]~Yr�0	�^�g~y�]~��0"""
    
    DEFAULT_KEY_MAP = {
        183: ("talk", Action.TALK_PRESS, Action.TALK_RELEASE),  # F13
        184: ("monologue_mute", Action.MONOLOGUE_TOGGLE, None),  # F14
        185: ("status_read", Action.STATUS_READ, None),           # F15
        186: ("logbook", Action.LOGBOOK, None),                   # F16
        187: ("emergency_stop", Action.EMERGENCY_STOP, None),     # F17
        115: ("volume_up", Action.VOLUME_UP, None),               # KEY_VOLUMEUP
        114: ("volume_down", Action.VOLUME_DOWN, None),           # KEY_VOLUMEDOWN
    }
    
    def __init__(self, device_path: str = "/dev/input/event12",
                 key_config: Optional[Dict] = None,
                 callback: Optional[Callable] = None):
        """
        Args:
            device_path: evdev]~�0�0g~d�g~y�]~�N[0
            key_config: g~m�]~|���m���2Y|��0onfig:~n�keys[�h����0|��0
            callback: g~b�g~o�g~w�]~g�]~s��z�c�k�N��0�0g~s�]~|�]~k�]~��0g~o� (action: str) -> None
        """
        self.device_path = device_path
        self.callback = callback
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._device: Optional[object] = None
        
        # g~m�]~|�]~�i�0]~�sg��ro��0
        self.key_map = dict(self.DEFAULT_KEY_MAP)
        if key_config:
            self._apply_key_config(key_config)
    
    def _apply_key_config(self, key_config: Dict):
        """config.yaml:~n�g~m�]~|���m����XR�?���N"""
        config_to_action = {
            "talk": (Action.TALK_PRESS, Action.TALK_RELEASE),
            "monologue_mute": (Action.MONOLOGUE_TOGGLE, None),
            "status_read": (Action.STATUS_READ, None),
            "logbook": (Action.LOGBOOK, None),
            "emergency_stop": (Action.EMERGENCY_STOP, None),
            "volume_up": (Action.VOLUME_UP, None),
            "volume_down": (Action.VOLUME_DOWN, None),
        }
        
        new_map = {}
        for name, code in key_config.items():
            if name in config_to_action:
                press, release = config_to_action[name]
                new_map[code] = (name, press, release)
        
        if new_map:
            self.key_map = new_map
    
    def start(self):
        """]~j�g~y�]~]N�g~p���Sg�wQ|�;S�0]~�0Q0g~p�]~i�g~f�]~s�]~�\[0]~l�]~�0�0�0�0""
        if not EVDEV_AVAILABLE:
            logger.error("evdev[�j�g~d�]~s�g~y�]~;S�0]~k�2~"�0	�^�g~y�]~��0g~�[u�w���0:~*�*":~^S�")
            return
        
        self._running = True
        self._thread = threading.Thread(target=self._listen_loop, daemon=True)
        self._thread.start()
        logger.info(f"[InputListener] M�w���0 {self.device_path}")
    
    def stop(self):
        """]~j�g~y�]~]N�g~p�ۆ�am�b�"""
        self._running = False
        if self._thread:
            self._thread.join(timeout=3)
        logger.info("[InputListener] ۆ�am�b�")
    
    def _listen_loop(self):
        """]~a�g~d�]~s�]~j�g~y�]~]N�g~p�]~k�]~|�]~�f|����0��R�0�e����X{�%P3 �0�0""
        while self._running:
            try:
                self._device = InputDevice(self.device_path)
                logger.info(f"[InputListener] ]~�0�0g~d�g~y��e����0 {self._device.name}")
                
                for event in self._device.read_loop():
                    if not self._running:
                        break
                    
                    if event.type != ecodes.EV_KEY:
                        continue
                    
                    if event.code in self.key_map:
                        name, press_action, release_action = self.key_map[event.code]
                        
                        if event.value == 1 and press_action:  # �|�s��0
                            logger.debug(f"[InputListener] PRESS: {name} -> {press_action}")
                            self._fire(press_action)
                        elif event.value == 0 and release_action:  # ]~j�]~j�]~|�g~y�
                            logger.debug(f"[InputListener] RELEASE: {name} -> {release_action}")
                            self._fire(release_action)
                    else:
                        if event.value == 1:
                            logger.info(f"[InputListener] [�j�]~�i�0]~�e�g~p�g~m�]~|�: code={event.code}")
                
            except FileNotFoundError:
                logger.warning(f"[InputListener] ]~�0�0g~d�g~y�[�j����a�0: {self.device_path}")
                time.sleep(5)
            except PermissionError:
                logger.error(f"[InputListener] ��i��I�x�]v�s�: {self.device_path}")
