#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rs]~bg~x]~e]~|]~k
ALSA:~gWAVrs2~ush-to-talk / ]~;SR0]~ksaǇ~"a0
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
    """sprs"""
    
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
        rsSg0
        
        Returns:
            z	6ZAV]~C0g~d]~k]~N[0
        """
        with self._lock:
            if self._recording:
                logger.warning("[Recorder] Lb:~krssm")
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
                logger.info(f"[Recorder] rsSg0 {self._output_path}")
                return self._output_path
                
            except Exception as e:
                logger.error(f"[Recorder] rsSg]NJ0]~i]~|: {e}")
                self._recording = False
                return ""
    
    def stop(self) -> str:
        """
        rsۆamb
        
        Returns:
            rsWAV]~C0g~d]~k]~N[0
        """
        with self._lock:
            if not self._recording:
                return ""
            
            try:
                if self._process and self._process.poll() is None:
                    self._process.terminate()
                    self._process.wait(timeout=3)
            except Exception as e:
                logger.error(f"[Recorder] rsۆambg~h]~i]~|: {e}")
                if self._process:
                    self._process.kill()
            
            self._recording = False
            path = self._output_path
            
            # ]~C0g~d]~kah|
            if os.path.exists(path) and os.path.getsize(path) > 44:  # WAV]~%P0]~es0
                logger.info(f"[Recorder] rs_z0 {path} ({os.path.getsize(path)} bytes)")
                return path
            else:
                logger.warning("[Recorder] rs]~C0g~d]~k:~jiz:~~:~n0smc")
                return ""
    
    def cleanup(self):
        """sN00g~ag~d]~kOR"""
        if self._output_path and os.path.exists(self._output_path):
            try:
                os.remove(self._output_path)
            except Exception:
                pass
