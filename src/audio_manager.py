#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AudioManager0xympq7;S0]~*0g~x]~c]~|00
rs/TQ/lg~Xh/>YMg~CRxla0 2~+"kv7xNAbg~[a_g"

jNzf: 
Yiq(1) > e>YM(2) > >Xxx>YM(3) > lg~Xh(4)
g~y]~00]~0 IDLE / LISTENING / THINKING / SPEAKING
"""

import os
import sys
import time
import queue
import subprocess
import threading
import tempfile
import logging
import signal
from enum import Enum
from typing import Optional, Dict, Any
from pathlib import Path

# 7_0]~0S0]~|g~x:~]NIg~d]~s]~4f0]~0
from audio.stt_engine import create_stt_engine
from audio.tts_engine import create_tts_engine
from audio.recorder import Recorder
from audio.input_listener import InputListener, Action
from audio.monologue_engine import MonologueEngine
from audio.system_status import get_system_status_text

logger = logging.getLogger(__name__)


class AudioState(Enum):
    IDLE = "idle"
    LISTENING = "listening"
    THINKING = "thinking"
    SPEAKING = "speaking"


class Priority(Enum):
    TALK = 1
    EMERGENCY = 2
    NOTIFICATION = 3
    MONOLOGUE = 4


class SpeakRequest:
    """TQ]~jg~og~hg~y]~0""
    def __init__(self, text: str, priority: Priority, volume: float = 0.7,
                 category: str = "general"):
        self.text = text
        self.priority = priority
        self.volume = volume
        self.category = category


class AudioManager:
    """spq7;S0]~*0g~x]~c]~|"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Args:
            config: config.yaml:~n0ny
        """
        self.config = config
        self.state = AudioState.IDLE
        self._state_lock = threading.Lock()
        self._speak_lock = threading.Lock()
        self._speak_queue: queue.PriorityQueue = queue.PriorityQueue()
        self._running = False
        
        # AIv]N0g~ag~d]~k00LED/GUI>c3zh00
        self.ai_audio_state_file = "/var/run/ai_audio_state.json"
        
        # sepRhm0
        vol_cfg = config.get("volume", {})
        self.conversation_volume = vol_cfg.get("conversation", 0.70)
        self.monologue_volume = vol_cfg.get("monologue", 0.25)
        self.monologue_night_volume = vol_cfg.get("monologue_night", 0.15)
        self.notification_volume = vol_cfg.get("notification", 0.50)
        self.emergency_volume = vol_cfg.get("emergency", 1.00)
        self.max_volume = vol_cfg.get("max_volume", 0.85)
        self.volume_step = vol_cfg.get("step", 0.05)
        
        # g~h]~sg~x]~sDf`0
        self.stt = None
        self.tts = None
        self.recorder = None
        self.listener = None
        self.monologue = None
        
        self._init_engines()
        
        # LLM"ameU0]~|]~k]~0g~o0NdY:~]NIm2Y|0
        self.llm_callback = None
        
        # ʕjlwLe_U0]~|]~k]~0g~o0NdY:~]NIm2Y|0
        self.logbook_callback = None
    
    def _init_engines(self):
        """70J0]~sg~x]~sg~0[nU"""
        # STT
        try:
            stt_cfg = self.config.get("stt", {})
            self.stt = create_stt_engine(stt_cfg)
            logger.info(f"[AudioManager] STT: {stt_cfg.get('engine', 'whisper_cpp')}")
        except Exception as e:
            logger.error(f"[AudioManager] STTDf`dq(0 {e}")
        
        # TTS
        try:
            tts_cfg = self.config.get("tts", {})
            self.tts = create_tts_engine(tts_cfg)
            logger.info(f"[AudioManager] TTS: {tts_cfg.get('engine', 'piper')}")
        except Exception as e:
            logger.error(f"[AudioManager] TTSDf`dq(0 {e}")
        
        # Recorder
        rec_cfg = self.config.get("recording", {})
        self.recorder = Recorder(
            sample_rate=rec_cfg.get("sample_rate", 16000),
            channels=rec_cfg.get("channels", 1),
            device=rec_cfg.get("device", "default"),
            max_duration=rec_cfg.get("max_duration", 30),
        )
        
        # Input Listener
        input_cfg = self.config.get("input", {})
        key_cfg = self.config.get("keys", {})
        self.listener = InputListener(
            device_path=input_cfg.get("device_path", "/dev/input/event12"),
            key_config=key_cfg,
            callback=self._on_action,
        )
        
        # Monologue
        mono_cfg = self.config.get("monologue", {})
        self.monologue = MonologueEngine(
            min_interval=mono_cfg.get("min_interval_min", 7),
            max_interval=mono_cfg.get("max_interval_min", 25),
            quiet_start=mono_cfg.get("quiet_hours_start", 22),
            quiet_end=mono_cfg.get("quiet_hours_end", 6),
            enabled=mono_cfg.get("enabled", True),
        )
    
    # ========== g~y]~00]~na0==========
    
    def _set_state(self, state: AudioState):
        with self._state_lock:
            self.state = state
            logger.info(f"[AudioManager] State -> {state.value}")
            self._write_state()
    
    def _write_state(self):
        """v]NR]~C0g~d]~k:~kVx:~i0:~f|0LED/GUI>c3zh00""
        try:
            import json
            with open(self.ai_audio_state_file, 'w') as f:
                json.dump({"state": self.state.value}, f)
        except Exception:
            pass
    
    # ========== g~bg~og~w]~g]~s]~
N]~\ ==========
    
    def _on_action(self, action: str):
        """e	^g~y]~0:~]NI:~ng~bg~og~w]~g]~sg~00""
        handlers = {
            Action.TALK_PRESS: self._handle_talk_press,
            Action.TALK_RELEASE: self._handle_talk_release,
            Action.MONOLOGUE_TOGGLE: self._handle_monologue_toggle,
            Action.STATUS_READ: self._handle_status_read,
            Action.LOGBOOK: self._handle_logbook,
            Action.EMERGENCY_STOP: self._handle_emergency_stop,
            Action.VOLUME_UP: self._handle_volume_up,
            Action.VOLUME_DOWN: self._handle_volume_down,
        }
        handler = handlers.get(action)
        if handler:
            handler()
    
    def _handle_talk_press(self):
        """F13|s0 rsSg0""
        if self.state == AudioState.SPEAKING:
            return  # TQsm:~orsV5"mb
        
        self._set_state(AudioState.LISTENING)
        self.recorder.start()
    
    def _handle_talk_release(self):
        """F13]~j]~j]~|g~y: rsۆamb z0STT z0LLM z0TTS"""
        if self.state != AudioState.LISTENING:
            return
        
        wav_path = self.recorder.stop()
        if not wav_path:
            self._set_state(AudioState.IDLE)
            fail_msg = self.config.get("failsafe", {}).get(
                "stt_fail_message", "i3 ?`Lg~:~c:~n"g~"S]~i[0g~]~|"
            )
            self.speak(fail_msg, Priority.TALK, self.conversation_volume)
            return
        
        # ]~0g~og~p]~ig~f]~s]~\0f0
        threading.Thread(target=self._process_talk, args=(wav_path,), daemon=True).start()
    
    def _process_talk(self, wav_path: str):
        """
Yiqf00g~d]~Rg~d]~s: STT z0LLM z0TTS"""
        try:
            # STT
            self._set_state(AudioState.THINKING)
            text = ""
            if self.stt:
                text = self.stt.transcribe(wav_path)
            
            # sN00g~ag~d]~kOR
            try:
                os.remove(wav_path)
            except Exception:
                pass
            
            if not text:
                fail_msg = self.config.get("failsafe", {}).get(
                    "stt_fail_message", "i3 ?`Lg~:~c:~n"g~"S]~i[0g~]~|"
                )
                self.speak(fail_msg, Priority.TALK, self.conversation_volume)
                return
            
            logger.info(f"[AudioManager] ]m0 {text}")
            
            # LLM"am0
            response = ""
            if self.llm_callback:
                try:
                    response = self.llm_callback(text)
                except Exception as e:
                    logger.error(f"[AudioManager] LLMg~h]~i]~|: {e}")
                    response = ":~00g~"%g~0%:~hg~h]~i]~|:~`0:~n)":~n2~0g~"S]~i[0g~]~|"
            else:
                response = f"2~text}2~*%:~f:~c:~n02~0z0gc:~p:~0|0
            
            # TTSTQ
            self.speak(response, Priority.TALK, self.conversation_volume)
            
        except Exception as e:
            logger.error(f"[AudioManager] 
Yiqf0J0]~i]~|: {e}")
            self._set_state(AudioState.IDLE)
    
    def _handle_monologue_toggle(self):
        """F14: lg~Xh]~n]~|]~;S0g~p]~k"""
        if self.monologue:
            muted = self.monologue.toggle_mute()
            msg = "lg~Xh]~n]~|]~;S :~nH" if muted else "lg~XhWU^:~6TK:~m"
            self.speak(msg, Priority.NOTIFICATION, self.notification_volume)
    
    def _handle_status_read(self):
        """F15: g~wg~y]~0vsjm:~s"""
        text = get_system_status_text()
        self.speak(text, Priority.NOTIFICATION, self.conversation_volume)
    
    def _handle_logbook(self):
        """F16: ʕjlwLe0""
        if self.logbook_callback:
            try:
                entry = self.logbook_callback()
                self.speak(f"ʕjlwLe_!,Px2~0entry}", Priority.NOTIFICATION, self.conversation_volume)
            except Exception as e:
                self.speak("Le_0,Px:~kg~h]~i]~|:~`0:~nH", Priority.NOTIFICATION, self.conversation_volume)
        else:
            self.speak("ʕjlwLehin0:~o:~~:~Ysm:~p:~0, Priority.NOTIFICATION, self.conversation_volume)
    
    def _handle_emergency_stop(self):
        """F17: eۆamb"""
        self.speak("eۆamb:~6TK:~m2~"0g~yg~]~|", Priority.EMERGENCY, self.emergency_volume)
        # ƇN 0%:~fzq_z0R0%
        time.sleep(2)
        try:
            subprocess.run(
                ["sudo", "systemctl", "stop", "autonomous-ai.service"],
                timeout=10
            )
            logger.warning("[AudioManager] eۆambna0)
        except Exception as e:
            logger.error(f"[AudioManager] eۆambg~h]~i]~|: {e}")
    
    def _handle_volume_up(self):
        """]~1_0: seKP"""
        self._adjust_volume(self.volume_step)
    
    def _handle_volume_down(self):
        """]~1_0: seaOWN"""
        self._adjust_volume(-self.volume_step)
    
    def _adjust_volume(self, delta: float):
        """wpctl:~gsepRj(t"""
        try:
            if delta > 0:
                subprocess.run(
                    ["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@",
                     f"{abs(delta):.2f}+"],
                    timeout=3
                )
            else:
                subprocess.run(
                    ["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@",
                     f"{abs(delta):.2f}-"],
                    timeout=3
                )
        except Exception as e:
            logger.error(f"[AudioManager] sepRj(tg~h]~i]~|: {e}")
    
    # ========== TQ ==========
    
    def speak(self, text: str, priority: Priority = Priority.NOTIFICATION,
              volume: float = 0.5):
        """]~0O0g~y]~;SRspTQg~m]~e]~|:~k}	"""
        self._speak_queue.put((priority.value, time.time(), SpeakRequest(text, priority, volume)))
    
    def _speak_worker(self):
        """TQ]~o]~|g~k]~|g~y]~l]~00"""
        while self._running:
            try:
                _, _, req = self._speak_queue.get(timeout=1)
            except queue.Empty:
                continue
            
            with self._speak_lock:
                self._do_speak(req)
    
    def _do_speak(self, req: SpeakRequest):
        """nW:~nTTS + TQ"""
        if not self.tts:
            logger.warning("[AudioManager] TTSg~h]~sg~x]~s:~j:~0)
            return
        
        prev_state = self.state
        self._set_state(AudioState.SPEAKING)
        
        try:
            # WAVn0
            fd, wav_path = tempfile.mkstemp(suffix=".wav", prefix="tts_")
            os.close(fd)
            
            success = self.tts.synthesize(req.text, wav_path)
            if not success:
                logger.warning("[AudioManager] TTS7W0q(0)
                self._set_state(AudioState.IDLE)
                return
            
            # sepRhm0
            try:
                vol = min(req.volume, self.max_volume)
                subprocess.run(
                    ["wpctl", "set-volume", "@DEFAULT_AUDIO_SINK@", f"{vol:.2f}"],
                    timeout=3
                )
            except Exception:
                pass
            
            # g~y]~0g~j;u + TQ
            play_path = wav_path
            playback_cfg = self.config.get("playback", {})
            device = playback_cfg.get("device", "default")
            stereo = playback_cfg.get("stereo", False)
            
            if stereo:
                stereo_path = wav_path.replace(".wav", "_stereo.wav")
                try:
                    subprocess.run(
                        ["sox", wav_path, stereo_path, "channels", "2"],
                        timeout=10,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                    if os.path.exists(stereo_path):
                        play_path = stereo_path
                except Exception:
                    pass  # ;u䒟q(sQ:~o]~b]~1_]~k:~n:~~:~~TQ
            
            # TQ
            aplay_cmd = ["aplay"]
            if device != "default":
                aplay_cmd.extend(["-D", device])
            aplay_cmd.append(play_path)
            
            subprocess.run(
                aplay_cmd,
                timeout=30,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            
            # sN00g~ag~d]~kOR
            for p in [wav_path, wav_path.replace(".wav", "_stereo.wav")]:
                try:
                    if os.path.exists(p):
                        os.remove(p)
                except Exception:
                    pass
            
        except Exception as e:
            logger.error(f"[AudioManager] TQg~h]~i]~|: {e}")
        finally:
            self._set_state(AudioState.IDLE)
    
    # ========== lg~Xh]~"I0]~0Q0 ==========
    
    def _monologue_worker(self):
        """lg~Xh]~o]~|g~k]~|g~y]~l]~00"""
        while self._running:
            try:
                if self.monologue and self.state == AudioState.IDLE:
                    text = self.monologue.check_and_generate()
                    if text:
                        vol = self.monologue.get_volume(
                            self.monologue_volume,
                            self.monologue_night_volume
                        )
                        self.speak(text, Priority.MONOLOGUE, vol)
                        logger.info(f"[Monologue] {text}")
            except Exception as e:
                logger.error(f"[Monologue] g~h]~i]~|: {e}")
            
            time.sleep(10)  # 10X^O뚐e0]~"I0]~0Q0
    
    # ========== LINE g~s]~i]~YrsYa ==========
    
    AUDIO_CMD_FILE = "/tmp/shipos_audio_cmd.json"
    
    def _line_cmd_worker(self):
        """LINEspg~s]~i]~\0]~|]~j]~sg~p]~o]~|g~k]~|"""
        import json as _json
        last_timestamp = ""
        
        while self._running:
            try:
                if os.path.exists(self.AUDIO_CMD_FILE):
                    with open(self.AUDIO_CMD_FILE, 'r', encoding='utf-8') as f:
                        cmd = _json.load(f)
                    
                    ts = cmd.get("timestamp", "")
                    if ts != last_timestamp:
                        last_timestamp = ts
                        self._handle_line_cmd(cmd)
                        # f0x;S)"]~C0g~d]~kg~pd
                        try:
                            os.remove(self.AUDIO_CMD_FILE)
                        except Exception:
                            pass
            except Exception as e:
                logger.error(f"[LINE CMD] g~h]~i]~|: {e}")
            
            time.sleep(2)  # 2X^O뚐e0]~4f0]~j]~sg~p
    
    def _handle_line_cmd(self, cmd: dict):
        """LINEg~s]~i]~\Rf0""
        action = cmd.get("action", "")
        params = cmd.get("params", {})
        
        if action == "speak":
            text = params.get("text", "")
            if text:
                self.speak(text, Priority.NOTIFICATION, self.conversation_volume)
                logger.info(f"[LINE CMD] m:~s: {text}")
        
        elif action == "monologue_mute":
            if self.monologue:
                self.monologue.muted = True
                self.speak("lg~Xh]~n]~|]~;S :~nH", Priority.NOTIFICATION, self.notification_volume)
        
        elif action == "monologue_unmute":
            if self.monologue:
                self.monologue.muted = False
                self.speak("lg~XhWU^:~6TK:~m", Priority.NOTIFICATION, self.notification_volume)
        
        elif action == "status_read":
            text = get_system_status_text()
            self.speak(text, Priority.NOTIFICATION, self.conversation_volume)
        
        elif action == "change_voice":
            voice = params.get("voice", "nova")
            if self.tts and hasattr(self.tts, 'voice'):
                self.tts.voice = voice
                self.speak(f"pg~\uvoice}:~k\4":~nH", Priority.NOTIFICATION, self.notification_volume)
                logger.info(f"[LINE CMD] p;u\: {voice}")
    
    # ========== ]~ig~d]~W0g~dg~o]~k ==========
    
    def start(self):
        """AudioManagerMw0""
        self._running = True
        
        # e	^g~y]~0Sg0
        if self.listener:
            self.listener.start()
        
        # TQ]~o]~|g~k]~|
        threading.Thread(target=self._speak_worker, daemon=True).start()
        
        # lg~Xh]~o]~|g~k]~|
        threading.Thread(target=self._monologue_worker, daemon=True).start()
        
        # LINEg~s]~i]~\0]~|]~j]~sg~p
        threading.Thread(target=self._line_cmd_worker, daemon=True).start()
        
        logger.info("[AudioManager] MwRn_z0)
        self.speak(":~0F:~kg~0SMw0@&:~og~;Sg"2~"0g~yg~]~|", Priority.NOTIFICATION, self.notification_volume)
    
    def stop(self):
        """AudioManagerۆamb"""
        self._running = False
        if self.listener:
            self.listener.stop()
        logger.info("[AudioManager] ۆamb")
    
    def run_forever(self):
        """Lxu0]~|]~f|0ystemdh00""
        self.start()
        try:
            while self._running:
                time.sleep(1)
        except KeyboardInterrupt:
            pass
        finally:
            self.stop()


# ========== g~h]~s]~;S]~|]~4fF0]~s]~0==========

def main():
    """systemdMwUaQu"""
    import yaml
    
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] [%(levelname)s] %(name)s: %(message)s',
        handlers=[
            logging.FileHandler("/home/pi/autonomous_ai/logs/audio.log"),
            logging.StreamHandler(),
        ]
    )
    
    config_path = os.path.join(os.path.dirname(__file__), "config.yaml")
    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    manager = AudioManager(config)
    
    def sig_handler(signum, frame):
        manager.stop()
        sys.exit(0)
    
    signal.signal(signal.SIGTERM, sig_handler)
    signal.signal(signal.SIGINT, sig_handler)
    
    manager.run_forever()


if __name__ == "__main__":
    main()
