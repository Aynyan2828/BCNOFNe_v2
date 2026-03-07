#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTSエンジン（音声合成）抽象化 + 実装
Docker環境対応版: Voicevox API / OpenAI TTS / Piper
"""

import os
import subprocess
import tempfile
import time
import logging
import requests
import json
from abc import ABC, abstractmethod
from typing import Optional

logger = logging.getLogger(__name__)


class TTSEngine(ABC):
    """TTSエンジン抽象基底クラス"""
    name: str = "unknown"
    speaker_id: int = 47
    
    @abstractmethod
    def synthesize(self, text: str, output_path: str, speed: float = 1.0) -> bool:
        pass


class VoicevoxTTS(TTSEngine):
    """Voicevox API 経由の音声合成 (Docker対応)"""
    
    def __init__(self, api_url: str = "http://voicevox:50021", speaker_id: int = 47, speed: float = 1.0):
        self.api_url = api_url.rstrip('/')
        self.speaker_id = speaker_id
        self.default_speed = speed
        self.name = "nurse_robo"
        
    def synthesize(self, text: str, output_path: str, speed: float = 1.0) -> bool:
        """Voicevox APIで合成"""
        try:
            # 1. 音声クエリの作成
            query_res = requests.post(
                f"{self.api_url}/audio_query",
                params={"text": text, "speaker": self.speaker_id},
                timeout=10
            )
            if query_res.status_code != 200:
                logger.error(f"[TTS] Voicevox query failed: {query_res.text}")
                return False
                
            query_data = query_res.json()
            query_data["speedScale"] = speed or self.default_speed
            
            # 2. 音声合成の実行
            synth_res = requests.post(
                f"{self.api_url}/synthesis",
                params={"speaker": self.speaker_id},
                data=json.dumps(query_data),
                timeout=30
            )
            if synth_res.status_code != 200:
                logger.error(f"[TTS] Voicevox synthesis failed: {synth_res.text}")
                return False
                
            with open(output_path, "wb") as f:
                f.write(synth_res.content)
            
            return True
        except Exception as e:
            logger.error(f"[TTS] Voicevox API Error: {e}")
            return False


class OpenAITTS(TTSEngine):
    """OpenAI TTS API"""
    
    def __init__(self, model: str = "tts-1", voice: str = "shimmer"):
        self.model = model
        self.voice = voice
        self.name = "openai"
    
    def synthesize(self, text: str, output_path: str, speed: float = 1.0) -> bool:
        try:
            from openai import OpenAI
            client = OpenAI()
            
            response = client.audio.speech.create(
                model=self.model,
                voice=self.voice,
                input=text,
                speed=speed,
                response_format="wav"
            )
            response.write_to_file(output_path)
            return True
        except Exception as e:
            logger.error(f"[TTS] OpenAI TTS Error: {e}")
            return False


class HybridTTS(TTSEngine):
    """ハイブリッドTTS（キャッシュ対応）"""
    
    def __init__(self, local_tts: TTSEngine, cloud_tts: TTSEngine, cache_dir: str = "/data/cache/voice"):
        self.local_tts = local_tts
        self.cloud_tts = cloud_tts
        self.cache_dir = cache_dir
        self.mode = "HYBRID" # "NURSE", "OPENAI", "HYBRID"
        self.speaker_id = local_tts.speaker_id
        os.makedirs(self.cache_dir, exist_ok=True)

    def synthesize(self, text: str, output_path: str, speed: float = 1.0) -> bool:
        import hashlib
        import shutil

        # キャッシュチェック
        cache_key = f"{text}|{self.speaker_id}|{speed}|{self.mode}".encode('utf-8')
        cache_hash = hashlib.sha1(cache_key).hexdigest()
        cache_path = os.path.join(self.cache_dir, f"{cache_hash}.wav")

        if os.path.exists(cache_path):
            shutil.copy2(cache_path, output_path)
            return True

        # モードに応じたエンジン選択
        engine = self.local_tts if self.mode != "OPENAI" else self.cloud_tts
        
        success = engine.synthesize(text, output_path, speed)
        
        if success and os.path.exists(output_path):
            shutil.copy2(output_path, cache_path)
            return True
        
        # ローカルが失敗した場合はOpenAIにフォールバック
        if engine == self.local_tts and self.mode == "HYBRID":
            logger.warning("[TTS] Local fail, falling back to OpenAI")
            success = self.cloud_tts.synthesize(text, output_path, speed)
            return success
            
        return False


def create_tts_engine(config: dict) -> TTSEngine:
    """設定からエンジンを作成"""
    cfg_v = config.get("voicevox", {})
    local = VoicevoxTTS(
        api_url=cfg_v.get("api_url", "http://voicevox:50021"),
        speaker_id=cfg_v.get("speaker_id", 47)
    )
    
    cfg_o = config.get("openai_tts", {})
    cloud = OpenAITTS(
        model=cfg_o.get("model", "tts-1"),
        voice=cfg_o.get("voice", "shimmer")
    )
    
    engine_type = config.get("engine", "hybrid")
    if engine_type == "hybrid":
        return HybridTTS(local, cloud)
    elif engine_type == "openai_tts":
        return cloud
    else:
        return local
