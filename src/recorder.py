#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
��r���s�]~b�g~x�]~e�]~|�]~k�
ALSA:~g�WAV��r���s�2~�ush-to-talk / ]~;SR0]~k�s�a�Ǉ~�"��a��0
"""

import os
import subprocess
import tempfile
import time
import logging
import threading
from typing import Optional

logger = logging.getLogger(__name__)


class Recorder:
    """��s���p���r���s�"""
    
    def __init__(self, sample_rate: int = 16000, channels: int = 1,
                 device: str = "default", max_duration: int = 30):
        self.sample_rate = sample_rate
        self.channels = channels
        self.device = device
        self.max_duration = max_duration
        
        self._process: Optional[subprocess.Popen] = None
        self._output_path: str = ""
        self._recording = False
        self._lock = threading.Lock()
    
    @property
    def is_recording(self) -> bool:
        return self._recording
    
    def start(self) -> str:
        """
        ��r���s���Sg��0
        
        Returns:
            �z�	�6ZAV]~�C0g~d�]~k�]~�N[0
        """
        with self._lock:
            if self._recording:
                logger.warning("[Recorder] L�b�:~k���r���s�s�m�")
                return self._output_path
            
            fd, self._output_path = tempfile.mkstemp(suffix=".wav", prefix="rec_")
            os.close(fd)
            
            try:
                self._process = subprocess.Popen(
                    [
                        "arecord",
                        "-D", self.device,
                        "-f", "S16_LE",
                        "-r", str(self.sample_rate),
                        "-c", str(self.channels),
                        "-d", str(self.max_duration),
                        self._output_path
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                self._recording = True
                logger.info(f"[Recorder] ��r���s���Sg��0 {self._output_path}")
                return self._output_path
                
            except Exception as e:
                logger.error(f"[Recorder] ��r���s���Sg�]NJ0]~i�]~|�: {e}")
                self._recording = False
                return ""
    
    def stop(self) -> str:
        """
        ��r���s�ۆ�am�b�
        
        Returns:
            ��r���s�WAV]~�C0g~d�]~k�]~�N[0
        """
        with self._lock:
            if not self._recording:
                return ""
            
            try:
                if self._process and self._process.poll() is None:
                    self._process.terminate()
                    self._process.wait(timeout=3)
            except Exception as e:
                logger.error(f"[Recorder] ��r���s�ۆ�am�b�g~h�]~i�]~|�: {e}")
                if self._process:
                    self._process.kill()
            
            self._recording = False
            path = self._output_path
            
            # ]~�C0g~d�]~k����ah�|�
            if os.path.exists(path) and os.path.getsize(path) > 44:  # WAV]~%P�0]~���e�s��0
                logger.info(f"[Recorder] ��r���s����_z��0 {path} ({os.path.getsize(path)} bytes)")
                return path
            else:
                logger.warning("[Recorder] ��r���s�]~�C0g~d�]~k�:~�ji�z�:~~�:~�n�0s���m�c�")
                return ""
    
    def cleanup(self):
        """s��N��0�0g~a�g~d�]~k��O�R"""
        if self._output_path and os.path.exists(self._output_path):
            try:
                os.remove(self._output_path)
            except Exception:
                pass
