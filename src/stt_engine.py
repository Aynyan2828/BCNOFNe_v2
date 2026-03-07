#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
STTg~h]~sg~x]~s0xymp]mGP|;uSkΖa0+ nc0
whisper.cpp0;SL0]~g~d]~sj(|0/ Whisper API0;S0g~i]~|]~k]~0g~o00
"""

import os
import subprocess
import tempfile
import time
import logging
from abc import ABC, abstractmethod
from typing import Optional

logger = logging.getLogger(__name__)


class STTEngine(ABC):
    """STTg~h]~sg~x]~s}ΖaSzQ0]~ig~y"""
    
    @abstractmethod
    def transcribe(self, wav_path: str) -> str:
        """
        WAV]~C0g~d]~kg~uP0g~mg~y]~;S!;u
        
        Args:
            wav_path: rsWAV]~C0g~d]~k]~N[0
            
        Returns:
            ]m%P0g~mg~y]~(|izA0m`0=]mOdq(f|0
        """
        pass


class WhisperCppSTT(STTEngine):
    """whisper.cpp ]~m]~|g~k]~kSTT"""
    
    def __init__(self, binary: str, model: str, language: str = "ja", threads: int = 4):
        self.binary = binary
        self.model = model
        self.language = language
        self.threads = threads
        
        if not os.path.exists(binary):
            raise FileNotFoundError(f"whisper.cpp binary not found: {binary}")
        if not os.path.exists(model):
            raise FileNotFoundError(f"whisper model not found: {model}")
    
    def transcribe(self, wav_path: str) -> str:
        """whisper.cpp:~g]~0O0g~y]~NU"""
        start = time.time()
        try:
            result = subprocess.run(
                [
                    self.binary,
                    "-m", self.model,
                    "-f", wav_path,
                    "-l", self.language,
                    "-t", str(self.threads),
                    "--no-timestamps",
                    "-otxt",
                ],
                capture_output=True, text=True, timeout=30
            )
            
            elapsed = time.time() - start
            logger.info(f"[STT] whisper.cpp f0Q0 {elapsed:.1f}X0)
            
            # z	^0g~mg~y]~;S0g~ag~d]~kg~[jmg~
            txt_path = wav_path + ".txt"
            if os.path.exists(txt_path):
                with open(txt_path, 'r', encoding='utf-8') as f:
                    text = f.read().strip()
                os.remove(txt_path)
                return text
            
            # stdout fallback
            text = result.stdout.strip()
            # whisper.cpp:~nz	^g~\0g~mg~y]~x0R}z
            lines = [l.strip() for l in text.split('\n') if l.strip() and not l.startswith('[')]
            return " ".join(lines)
            
        except subprocess.TimeoutExpired:
            logger.error("[STT] whisper.cpp g~g~d]~g~bg~f]~0)
            return ""
        except Exception as e:
            logger.error(f"[STT] whisper.cpp g~h]~i]~|: {e}")
            return ""


class WhisperAPISTT(STTEngine):
    """OpenAI Whisper API STT0;S0g~i]~|]~k]~0g~o00""
    
    def __init__(self, model: str = "whisper-1"):
        self.model = model
    
    def transcribe(self, wav_path: str) -> str:
        """Whisper API:~g]~0O0g~y]~NU"""
        try:
            import openai
            client = openai.OpenAI()
            
            with open(wav_path, 'rb') as f:
                result = client.audio.transcriptions.create(
                    model=self.model,
                    file=f,
                    language="ja"
                )
            return result.text.strip()
            
        except Exception as e:
            logger.error(f"[STT] Whisper API g~h]~i]~|: {e}")
            return ""


def create_stt_engine(config: dict) -> STTEngine:
    """mXg~UTTg~h]~sg~x]~sg~$XQ0""
    engine_type = config.get("engine", "whisper_cpp")
    
    if engine_type == "whisper_cpp":
        cfg = config.get("whisper_cpp", {})
        return WhisperCppSTT(
            binary=cfg.get("binary", "/home/pi/whisper.cpp/main"),
            model=cfg.get("model", "/home/pi/whisper.cpp/models/ggml-tiny.bin"),
            language=cfg.get("language", "ja"),
            threads=cfg.get("threads", 4),
        )
    elif engine_type == "whisper_api":
        cfg = config.get("whisper_api", {})
        return WhisperAPISTT(model=cfg.get("model", "whisper-1"))
    else:
        raise ValueError(f"[jOe:~nSTTg~h]~sg~x]~s: {engine_type}")
