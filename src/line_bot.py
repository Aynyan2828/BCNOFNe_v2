��#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Bot]~b�g~x�]~e�]~|�]~k�
g~y�]~�i�0:~]NI�:~n���0d�z�?��]{�%P�!>�YM�
"""

import os
import json
import subprocess
import uuid
import re
from datetime import datetime
from typing import Optional, Dict
from pathlib import Path
from dotenv import load_dotenv

# .env]~�C0g~d�]~k�g~�[j�m�:~��|�:~�
env_path = Path(__file__).parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    # ��c�V��]~�N[0g~�0i�f�:~�0
    load_dotenv("/home/pi/autonomous_ai/.env")
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import (
    MessageEvent, TextMessage, TextSendMessage,
    QuickReply, QuickReplyButton, MessageAction
)


class LINEBot:
    """LINE Bot g~o�]~i�g~y�"""
    
    def __init__(
        self,
        channel_access_token: Optional[str] = None,
        channel_secret: Optional[str] = None,
        target_user_id: Optional[str] = None
    ):
        """
        ��Df�`���0
        
        Args:
            channel_access_token: LINE Channel Access Token
            channel_secret: LINE Channel Secret
            target_user_id: >�YM��;S�0]~f�]~|�g~v�]~|�ID
        """
        self.channel_access_token = channel_access_token or os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
        self.channel_secret = channel_secret or os.getenv("LINE_CHANNEL_SECRET")
        self.target_user_id = target_user_id or os.getenv("LINE_TARGET_USER_ID")
        
        if not self.channel_access_token or not self.channel_secret:
            raise ValueError("LINE��]h�|����0��q�:~Zth�m����X�g~�_; :~�0*":~^S�")
        
        self.line_bot_api = LineBotApi(self.channel_access_token)
        self.handler = WebhookHandler(self.channel_secret)
        
        # ��r�e���b�z���*��0��0i��n�a��]NR���a���0
        self.pending_confirmations = {}
        
        # LINE���na��_�g~p�>�="�a�]~��g~p��0;S�0]~�K0]~k�]~�0FF�0�0
        self.exec_log_enabled = os.getenv("LINE_EXEC_LOG_ENABLED", "false").lower() == "true"
        self._exec_log_timeout = None  # s��N��0`	�y����`�0g~�g~d�]~��g~b�g~f�]~�0
    
    def send_message(self, message: str, user_id: Optional[str] = None) -> bool:
        """
        LINE]~a�]~�0]0]~|�g~x�g~^�="�a�
        
        Args:
            message: >�="�a�:~6TK�]~a�]~�0]0]~|�g~x�
            user_id: >�="�a��;S�]~|�g~v�]~|�ID�0�W k���X �:~j�:~�0��t�7�;S�0]~�0�0g~i�]~k�]~(�|��0
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        try:
            target = user_id or self.target_user_id
            
            if not target:
                print("g~h�]~i�]~|�: >�="�a��;S�]~|�g~v�]~|�ID:~Zth�m����X�g~�_; :~�0*":~^S�")
                return False
            
            self.line_bot_api.push_message(
                target,
                TextSendMessage(text=message)
            )
            
            return True
            
        except Exception as e:
            print(f"LINE]~a�]~�0]0]~|�g~x�>�="�a�g~h�]~i�]~|�: {e}")
            return False
    
    def send_startup_notification(self) -> bool:
        """
        M�w���f�YM�g~^�="�a�
        
        Returns:
            ��N�|:~�R�%g~krue
        """
        message = f""">===> g~w�g~y�]~�0�M�w���0

:~�0F�:~k�g~�0S�2~"�0��o�:~�R�%:~p�:~�0|��0

M�w���X�Q��{�: {datetime.now().strftime("%Y��t�%m[��0dL�e� %H:%M:%S")}
g~y�]~�0�0g~�g~y�: [OK] A�c���x�M�w���0
"""
        return self.send_message(message)
    
    def send_shutdown_notification(self, reason: str = ">��Xx�x����0z��0) -> bool:
        """
        ۆ�am�b�>�YM�g~^�="�a�
        
        Args:
            reason: ۆ�am�b���0p
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        message = f"""[=] g~w�g~y�]~�0�ۆ�am�b�

:~�0F�:~k�g~�0S�2~5"\Q��h�:~�R�%g~;S��0

ۆ�am�b�N��0�}: {datetime.now().strftime("%Y��t�%m[��0dL�e� %H:%M:%S")}
ۆ�am�b���0p: {reason}
"""
        return self.send_message(message)
    
    def send_execution_log(
        self,
        iteration: int,
        goal: str,
        commands: list,
        results: list
    ) -> bool:
        """
        ���na��_�g~p�g~^�="�a�
        
        Args:
            iteration: g~d�]~�0�]~|�g~w�]~g�]~s�!�j�?�w�
            goal: �~�h�h�:~n�6�n����0
            commands: ���na��_ �:~�nU0]~�i�]~�0
            results: ���na��ju�HQ�h
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        success_count = sum(1 for r in results if r.get("success", False))
        fail_count = len(results) - success_count
        
        message = f"""^��b ���na��_�g~p� #{iteration}

6�n����0 {goal}

���na��_U0]~�i�]~;uq: {len(commands)}
({�0��N�|: {success_count}
6{�0��q�(��0 {fail_count}

N��0�}: {datetime.now().strftime("%H:%M:%S")}
"""
        return self.send_message(message)
    
    def send_status(self, status_message: str) -> bool:
        """
        O�m�:~�0�a���w�YM�g~H�INE:~k�>�="�a�
        
        Args:
            status_message: �v���]N�]~�0]0]~|�g~x��0�N~��0 "�zs� ���na��_x�m�: ]~�C0g~d�]~k�(�t���0�0�0
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        return self.send_message(status_message)
    
    def is_exec_log_enabled(self) -> bool:
        """
        LINE���na��_�g~p�>�="�a�:~�h`	�y�:~]N�0g~g�]~�0Q0�0�Nx��N��0`	�y�����o�~�"��a|��0
        
        Returns:
            [�Yr�g:~j�g~krue
        """
        import time
        if self._exec_log_timeout and time.time() < self._exec_log_timeout:
            return True
        if self._exec_log_timeout and time.time() >= self._exec_log_timeout:
            self._exec_log_timeout = None  # g~�g~d�]~��g~b�g~f�]~�0
        return self.exec_log_enabled
    
    def send_error_notification(self, error_message: str) -> bool:
        """
        g~h�]~i�]~|�>�YM�g~^�="�a�
        
        Args:
            error_message: g~h�]~i�]~|�]~a�]~�0]0]~|�g~x�
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        message = f"""{���0�0g~h�]~i�]~|��z���0

{error_message}

�z���n�Q��{�: {datetime.now().strftime("%Y��t�%m[��0dL�e� %H:%M:%S")}
"""
        return self.send_message(message)
    
    def send_memory_summary(self, summary: str) -> bool:
        """
        ]~a�]~b�]~j���+"t��0R�>�="�a�
        
        Args:
            summary: ]~a�]~b�]~j�:~n���+"t��0
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        # LINE:~n�A��0m��sq��v����!Ǉ~�"��a|��W`��g�5000A��0m��f|��0
        if len(summary) > 4900:
            summary = summary[:4900] + "..."
        
        message = f"^�T{ ]~a�]~b�]~j�g~u�]~�i�]~|�\n\n{summary}"
        return self.send_message(message)
    
    def send_cost_alert(
        self,
        current_cost: float,
        threshold: float,
        alert_level: str = "U�h���0
    ) -> bool:
        """
        g~s�g~y�]~;SD0]~i�]~|�]~;SR�>�="�a�
        
        Args:
            current_cost: �~�h�h�:~n�g~s�g~y�]~(�|��N�0�0�0
            threshold: �~�߆d��0�N�0�0�0
            alert_level: g~b�]~i�]~|�]~;S�]~6T�
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        icons = {
            "U�h���0: "{���0�0,
            "��f�;��0: "^�7W",
            "ۆ�am�b�": "^�\"
        }
        icon = icons.get(alert_level, "{���0�0)
        
        message = f"""{icon} g~s�g~y�]~;SD0]~i�]~|�]~�0 {alert_level}

API���h�A�6T2 �~�߆d�:~k�U��e �:~~�:~�R�%

�~�h�h�:~n�g~s�g~y�]~�0 ��e�{current_cost:.2f}
�~�߆d�: ��e�{threshold:.2f}

{datetime.now().strftime("%Y��t�%m[��0dL�e� %H:%M:%S")}
"""
        return self.send_message(message)
    
    def request_billing_confirmation(
        self,
        action_description: str,
        estimated_cost: float,
        confirmation_id: str
    ) -> bool:
        """
        ��r�e���b�z���*��g~o�g~h�g~y�]~;SR�>�="�a�
        
        Args:
            action_description: g~b�g~o�g~w�]~g�]~s�:~n���l�O��0
            estimated_cost: ���ri�*�B�g~�U0g~y�]~(�|��N�0�0�0
            confirmation_id: R�z����]D
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        try:
            message = f"""^�x� ��r�e���b�z����0

��e�s�]N�0g~b�g~o�g~w�]~g�]~s�g~��n��na��_ �:~~�:~6T�?

g~b�g~o�g~w�]~g�]~s�: {action_description}
���ri�*�B�g~�U0g~y�]~�0 ��e�{estimated_cost:.2f}

10���0{�e���0�!"��am��e2 :~j�:~�0��t�7�;S�0��j���O0]~c�]~s�g~{�]~k�:~�L�:~~�:~6T��0
"""
            
            # g~o�g~d�]~�0Q0]~j�]~�R�g~d�]~�aa0]~s�g~�[�}�	���
            quick_reply = QuickReply(items=[
                QuickReplyButton(action=MessageAction(label="({�0��q�?�o�", text=f"��q�?�o�:{confirmation_id}")),
                QuickReplyButton(action=MessageAction(label="6{�0ኞ��Q", text=f"ኞ��Q:{confirmation_id}"))
            ])
            
            self.line_bot_api.push_message(
                self.target_user_id,
                TextSendMessage(text=message, quick_reply=quick_reply)
            )
            
            # ��0i��n�a��]NR���,Px�
            self.pending_confirmations[confirmation_id] = {
                "action": action_description,
                "cost": estimated_cost,
                "timestamp": datetime.now().isoformat()
            }
            
            return True
            
        except Exception as e:
            print(f"��r�e���b�z����W�="�a�g~h�]~i�]~|�: {e}")
            return False
    
    def create_webhook_app(self) -> Flask:
        """
        Webhook�h�:~n�Flaskg~b�]~�R�g~CR}��a�0
        
        Returns:
            Flaskg~b�]~�R�
        """
        app = Flask(__name__)
        
        @app.route("/webhook", methods=['POST'])
        def webhook():
            # �r�7���d��ah�|�
            signature = request.headers['X-Line-Signature']
            body = request.get_data(as_text=True)
            
            try:
                self.handler.handle(body, signature)
            except InvalidSignatureError:
                abort(400)
            
            return 'OK'
        
        @self.handler.add(MessageEvent, message=TextMessage)
        def handle_message(event):
            text = event.message.text
            
            # ��r�e���b�z���*��0"��am��eR�]~"I0]~�0Q0
            if text.startswith("��q�?�o�:") or text.startswith("ኞ��Q:"):
                confirmation_id = text.split(":", 1)[1]
                response = "��q�?�o�" if text.startswith("��q�?�o�:") else "ኞ��Q"
                
                if confirmation_id in self.pending_confirmations:
                    # R�z����Tu�HQ�hg~CR�Ofm�GP|��N(c:~n�]~b�g~x�]~e�]~|�]~k�:~]NI�?��0�0:~g�:~*�K�g~;Sg":~k��0�0
                    self._save_confirmation_result(confirmation_id, response)
                    
                    reply_text = f"[OK] {response}:~�R�%g~�0 if response == "��q�?�o�" else f"[NG] {response}:~�R�%g~�0
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=reply_text)
                    )
                else:
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="[!] R�z����]D:~Ztf�]N�%:~]NI�g~���0:~�0)
                    )
            else:
                # ڏy���e�:~j�g~s�]~�i�]~�\R�]~"I0]~�0Q0
                if text in ["ۆ�am�b�", "g~y�]~;S�0]~�0, "stop", "STOP"]:
                    # AIg~h�]~|�g~x�g~g�]~s�]~;SR�ۆ�am�b�
                    result = self._stop_ai_service()
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=result)
                    )
                elif text in ["��WU^", "M�w���0, "start", "START", "g~y�g~�]~|�]~�0]:
                    # AIg~h�]~|�g~x�g~g�]~s�]~;SR�M�w���0
                    result = self._start_ai_service()
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=result)
                    )
                elif text in ["�v����0, "g~y�]~�0�0g~�g~y�", "status", "STATUS"]:
                    # AIg~h�]~|�g~x�g~g�]~s�]~;S�0�v���]NR�R�z����0
                    result = self._check_ai_service_status()
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=result)
                    )
                elif text.lower() in ["log on", "]~m�g~p�on", "]~m�g~p�g~j�]~s�"]:
                    # LINE���na��_�g~p�g~CRx��N��0`	�y����S|��00���0�O�0�0
                    import time as _time
                    self._exec_log_timeout = _time.time() + 1800
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="^��b LINE���na��_�g~p�g~�00���0�O[�Yr�g:~k�:~�R*":~�R�%2~�0n��a�	�y�:~k�:~6TK�:~k�:~o�2~fuog off2~*��!>�="�a�:~�R; :~
N�%:~��2~�0)
                    )
                elif text.lower() in ["log off", "]~m�g~p�off", "]~m�g~p�g~j�]~�0]:
                    # LINE���na��_�g~p�g~$X%	�y����0
                    self._exec_log_timeout = None
                    self.exec_log_enabled = False
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="^��b LINE���na��_�g~p�g~$X%	�y�:~k�:~�R*":~�R�%2~�0)
                    )
                
                # === shipOS g~s�]~�i�]~�0===
                elif text.lower().startswith("mode ") or text.startswith("]~b�]~|�]~�0"):
                    mode_name = text.split(" ", 1)[1].strip().lower()
                    mode_map = {
                        "��j���0: "autonomous", "ʕj�l�w�": "autonomous", "sail": "autonomous",
                        "]~f�]~|�g~v�]~|�": "user_first", "�e���o�": "user_first", "port": "user_first",
                        "]~a�]~s�]~�0: "maintenance", "]~�\�0g~o�": "maintenance", "dock": "maintenance",
                        "5��0]	��0: "power_save", "ۆ�as��0: "power_save", "anchor": "power_save",
                        "g~{�]~|�]~�0: "safe", "(���n\": "safe", "sos": "safe",
                    }
                    resolved = mode_map.get(mode_name, mode_name)
                    valid_modes = ["autonomous", "user_first", "maintenance", "power_save", "safe"]
                    if resolved in valid_modes:
                        result = self._switch_ship_mode(resolved, "LINE��SZ����0]")
                        self.line_bot_api.reply_message(
                            event.reply_token, TextSendMessage(text=result))
                    else:
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=f"{���0�0s����0:~j�]~b�]~|�]~�0 {mode_name}\n[�Yr�g: autonomous/user_first/maintenance/power_save/safe"))
                
                elif text in ["]~%P�g~y�", "health", "ۆe��w�"]:
                    result = self._get_health_summary()
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["ʕj�l�w�L�e����0, "L�e����0, "logbook"]:
                    result = self._get_daily_log()
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["����_:~j�:~k�:~�R�%", "����_�� �:~�0, "today"]:
                    result = self._what_did_i_do()
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                # === ��s���p�g~s�]~�i�]~�0===
                elif text.startswith("��q�:~�R;  ") or text.startswith("say "):
                    speak_text = text.split(" ", 1)[1].strip()
                    result = self._audio_command("speak", {"text": speak_text})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["]~�n�]~|�]~�0, "mute"]:
                    result = self._audio_command("monologue_mute", {})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["]~�n�]~|�]~��g�c��d�", "unmute"]:
                    result = self._audio_command("monologue_unmute", {})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["��m�:~�s����", "�v����sj�m�:~�s����", "read status"]:
                    result = self._audio_command("status_read", {})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text.startswith("��p� ") or text.startswith("voice "):
                    voice_name = text.split(" ", 1)[1].strip().lower()
                    valid_voices = ["alloy", "echo", "fable", "onyx", "nova", "shimmer"]
                    if voice_name in valid_voices:
                        result = self._audio_command("change_voice", {"voice": voice_name})
                        self.line_bot_api.reply_message(
                            event.reply_token, TextSendMessage(text=result))
                    else:
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=f"{���0�0s����0:~j���p�: {voice_name}\n[�Yr�g: {', '.join(valid_voices)}"))
                
                elif text in ["��s���p�]~%P�]~�0, "voice help"]:
                    help_text = (
                        "^��w ��s���p�g~s�]~�i�]~bx����g�\n\n"
                        "2~Zti�q�:~�R;  3{����2~BW�0 ��0n��X�0g~m�g~y�]~;SR���m�:~�s����\n"
                        "2~�_�]~e�]~|�]~;S�BW�0 �l�g~X�h��g~���%A�b�\n"
                        "2~�_�]~e�]~|�]~��g�c��d�2~BW�0 �l�g~X�h��g~���0�:kn"
                        "2~Ztj�m�:~�s����2~BW�0 g~w�g~y�]~�0��v���]NR���m�:~�s����\n"
                        "2~�`c�p� nova2~BW�0 ��p�g~��d�;u�\\n"
                        "  (alloy/echo/fable/onyx/nova/shimmer)"
                    )
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=help_text))
                
                elif text in ["]~b�]~|�]~�0, "mode"]:
                    mode_data = self._read_current_mode()
                    mode_names = {
                        "autonomous": ">===> ��j���sPzl�w�", "user_first": "[PORT] �e���o���0i��0,
                        "maintenance": "{DOCK} ]~�\�0g~o��e�g~�0, "power_save": "--- ۆ�as��0, "safe": "!!! (���n\�a�?�w�"}
                    name = mode_names.get(mode_data.get("mode", ""), mode_data.get("mode", ""))
                    since = mode_data.get("since", "")[:19]
                    override = "�0�Wq��L0]~|�]~��0]~i�g~d�]~bx�m��0�0 if mode_data.get("override") else ""
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=f"�~�h�h�:~n�]~b�]~|�]~�0 {name}\n��Sg��0 {since}\n{override}"))
                
                else:
                    # �e�	�7^h�n���e�g~��a���0
                    event_type = self._classify_input(text)
                    self._save_event(event_type, text, event.source.user_id)
                    
                    if event_type == "query":
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=">> ���0g�c�2~"�0g~y�g~�]~|�2~�0`":~�n�:~Ztj��:~y�g~]N��g~���"�%g~�0�%:~h���0�%:~h�:~c�:~f�2~�0)
                        )
                    else:
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=f">> g~;S�g~;S�"�0g~y�g~�]~|��05" w:~�R�ʕj��o�g~�[h�m����X �:~�n�0:~�0��0n\n[NAV] 6�n�'��0Ma: {text}")
                        )
        
        return app
    
    def _save_confirmation_result(self, confirmation_id: str, response: str):
        """
        R�z����Tu�HQ�hg~CR�Ofm��0
        
        Args:
            confirmation_id: R�z����]D
            response: "��am���|���h�q�?�o�/ኞ��Q�0�0
        """
        result_file = f"/home/pi/autonomous_ai/billing/confirmations/{confirmation_id}.json"
        os.makedirs(os.path.dirname(result_file), exist_ok=True)
        
        with open(result_file, 'w', encoding='utf-8') as f:
            json.dump({
                "confirmation_id": confirmation_id,
                "response": response,
                "timestamp": datetime.now().isoformat()
            }, f, ensure_ascii=False, indent=2)
    
    def _classify_input(self, text: str) -> str:
        """
        �e�	�^�0g~m�g~y�]~;SR�^�n���e���d����X&g~�0
        
        Args:
            text: ]~f�]~|�g~v�]~|�:~n��e�	�^�0g~m�g~y�]~�0
            
        Returns:
            "query" or "goal"
        """
        # ɖj�`�
N�0g~�]~|�]~s��0�Wm�c���pRa�h��~��0�0
        query_patterns = [
            r'[?�0Ik',                    # �'Y�d��f�
            r'((�6T4":~f�|:~� �:~;S; )',         # (�6T4":~f���{�
            r'(��i�L�~aL��sx�i�|��i��f�)',          # ��i�L�<ys�{�
            r'^(�`:~j�:~k�|:~j�g~�0',           # ����0
            r'^(:~�0�%|:~i�:~P��p�|:~��g~�0',     # �'Y�d���0
            r'(���:~y�:~f�|:~�RI�:~y�:~f�)',         # ���:~y�:~f���{�
            r'(:~i�:~�0:~i�g~���!|:~i�g~�0',       # :~i�:~�0s�{�
            r'(:~�0K�|:~j�:~;:~g�:~*�K�)\s*[?�0Ik',  # ?�o�7�f�ɖj�`��0
            r'(:~h�:~o�|:~c�:~f��`:~c�:~f�:~j�:~k�)',   # ��Y~�i�ɖj�`��0
            r'(�N��|U���)',              # �N��]~{�U���
            r'(g~
N�g~_O�e�:~c�:~f�|:~�R�%:~f�)',   # O�e���!Pb�z����0
        ]
        
        text_stripped = text.strip()
        
        for pattern in query_patterns:
            if re.search(pattern, text_stripped):
                return "query"
        
        # O�m�:~�0�0g~m�g~y�]~(�|��00A��0m��]{�e�s�wQ|��\0;�}���d��b�:~g�:~j�:~�NL�:~p�ɖj�`�WNvh:~�0
        if len(text_stripped) <= 10 and not re.search(r'(:~�R; |:~�RM�|:~^H�|:~6TK�)$', text_stripped):
            return "query"
        
        return "goal"
    
    def _save_event(self, event_type: str, text: str, user_id: str):
        """
        g~d�]~6T�]~;SR�g~d�]~s�]~�a�0g~o�g~y�:~h���e�A�t�:~k��Ofm��0
        
        Args:
            event_type: "query" or "goal"
            text: ]~�0O0g~y�]~�0
            user_id: ]~f�]~|�g~v�]~|�ID
        """
        event_data = {
            "type": event_type,
            "text": text,
            "user_id": user_id,
            "timestamp": datetime.now().isoformat()
        }
        
        # 1) g~d�]~s�]~�a�0g~o�g~y�:~k��}���GP|��W�`�f���0O0]~e�]~|��0�0
        inbox_file = "/home/pi/autonomous_ai/commands/inbox.jsonl"
        os.makedirs(os.path.dirname(inbox_file), exist_ok=True)
        
        with open(inbox_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(event_data, ensure_ascii=False) + "\n")
        
        # 2) L�x����Xq�e�A�t�:~k��Ofm��0
        today = datetime.now().strftime("%Y%m%d")
        history_dir = f"/home/pi/autonomous_ai/commands/history/{today}"
        os.makedirs(history_dir, exist_ok=True)
        
        event_id = str(uuid.uuid4())
        history_file = os.path.join(history_dir, f"{event_id}.json")
        
        with open(history_file, 'w', encoding='utf-8') as f:
            json.dump({
                **event_data,
                "event_id": event_id
            }, f, ensure_ascii=False, indent=2)
    
    def _save_user_command(self, command: str, user_id: str):
        """
        ]~f�]~|�g~v�]~|�g~s�]~�i�]~�\R��Ofm�GP|��N~��hZ��HT��h��0�0
        
        Args:
            command: g~s�]~�i�]~�0
            user_id: ]~f�]~|�g~v�]~|�ID
        """
        # A�p�:~�R�g~d�]~6T�]~�WZ�
N0�Ofm��0
        self._save_event("goal", command, user_id)
    
    def _stop_ai_service(self) -> str:
        """
        AIg~h�]~|�g~x�g~g�]~s�]~;SW0]~|�]~��[0g~���%A�b�
        
        Returns:
            ��HQ�h]~a�]~�0]0]~|�g~x�
        """
        try:
            result = subprocess.run(
                ["sudo", "systemctl", "stop", "autonomous-ai.service"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                return "�zy��0�0AIg~h�]~|�g~x�g~g�]~s�]~;SR�ۆ�am�b�:~�R*":~�R�%\n\n��WU^:~6TK�:~k�:~o�2~�`�0�]N�*��!>�="�a�:~�R; :~
N�%:~��2~�0
            else:
                return f"{���0�0ۆ�am�b�:~k���q�(��R �:~~�:~�R�%\n\ng~h�]~i�]~|�: {result.stderr}"
        except Exception as e:
            return f"6{�0g~h�]~i�]~|�:~�j1S��n �:~~�:~�R�%: {str(e)}"
    
    def _start_ai_service(self) -> str:
        """
        AIg~h�]~|�g~x�g~g�]~s�]~;SW0]~|�]~��[0g~�[u�w���0
        
        Returns:
            ��HQ�h]~a�]~�0]0]~|�g~x�
        """
        try:
            result = subprocess.run(
                ["sudo", "systemctl", "start", "autonomous-ai.service"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                return "^�kV AIg~h�]~|�g~x�g~g�]~s�]~;SR�M�w��� �:~~�:~�R�%\n\n(�p�X���~��_�!�Bz}��aR���Sg�]N �:~~�:~6T��0
            else:
                return f"{���0�0M�w����!��q�(��R �:~~�:~�R�%\n\ng~h�]~i�]~|�: {result.stderr}"
        except Exception as e:
            return f"6{�0g~h�]~i�]~|�:~�j1S��n �:~~�:~�R�%: {str(e)}"
    
    def _check_ai_service_status(self) -> str:
        """
        AIg~h�]~|�g~x�g~g�]~s�]~;SW0]~|�]~��[0:~n��v���]NR�R�z����0
        
        Returns:
            �v���]N�]~�0]0]~|�g~x�
        """
        try:
            result = subprocess.run(
                ["systemctl", "is-active", "autonomous-ai.service"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            status = result.stdout.strip()
            
            if status == "active":
                return "({�0AIg~h�]~|�g~x�g~g�]~s�]~�0 ^�|��:Xx�m�\n\nۆ�am�b�:~6TK�:~k�:~o�2~�`�%A�b�2~*��!>�="�a�:~�R; :~
N�%:~��2~�0
            elif status == "inactive":
                return "�zy��0�0AIg~h�]~|�g~x�g~g�]~s�]~�0 ۆ�am�b�s�m�\n\nM�w���&g~]N�!:~o�2~�`�0�]N�*��!>�="�a�:~�R; :~
N�%:~��2~�0
            else:
                return f"{���0�0AIg~h�]~|�g~x�g~g�]~s�]~�0 {status}\n\n��s���p�:~o�]~m�g~p�g~$Xb�z���*� �:~f�:~
N�%:~��2~�0
        except Exception as e:
            return f"6{�0�v����rb�z���*�J0]~i�]~|�: {str(e)}"
    
    def run_webhook_server(self, host: str = "0.0.0.0", port: int = 5000):
        """
        Webhookg~u�]~|�]~��0g~�[u�w���0
        
        Args:
            host: ]~^[0]~�0
            port: ]~4f�0]~�0
        """
        app = self.create_webhook_app()
        app.run(host=host, port=port)
    
    # === shipOS >�c�3�z�]~a�g~}�]~�0�0 ===
    
    SHIP_MODE_FILE = "/home/pi/autonomous_ai/state/ship_mode.json"
    MODE_HISTORY_FILE = "/home/pi/autonomous_ai/state/mode_history.jsonl"
    HEALTH_HISTORY_FILE = "/home/pi/autonomous_ai/state/health_history.jsonl"
    SHIPS_LOG_DIR = "/home/pi/autonomous_ai/state/ships_log"
    
    def _read_current_mode(self) -> dict:
        """�~�h�h�:~n�]~b�]~|�]~偾a��]NR���m�:~�?��`J�"""
        try:
            if os.path.exists(self.SHIP_MODE_FILE):
                with open(self.SHIP_MODE_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        return {"mode": "autonomous", "since": "", "override": False}
    
    AUDIO_CMD_FILE = "/tmp/shipos_audio_cmd.json"
    
    def _audio_command(self, action: str, params: dict) -> str:
        """��s���p�g~u�]~�`Y0g~y�]~�0�:~k�g~s�]~�i�]~�\R�>�="�a��0;S�0g~a�g~d�]~k�]~6T�0g~y�IPC�0�0""
        try:
            cmd = {
                "action": action,
                "params": params,
                "timestamp": datetime.now().isoformat(),
                "source": "line"
            }
            with open(self.AUDIO_CMD_FILE, 'w', encoding='utf-8') as f:
                json.dump(cmd, f, ensure_ascii=False)
            
            action_names = {
                "speak": "^��w ��m�:~�s����g~s�]~�i�]~�\R�>�="�a�:~�R*":~�R�%",
                "monologue_mute": "^�� �l�g~X�h��g~uP�]~e�]~|�]~;S �:~~�:~�R�%",
                "monologue_unmute": "^��w �l�g~X�h��g~���0�]N �:~~�:~�R�%",
                "status_read": "^��b �v����sj�m�:~�s����g~^U^ˇ]N �:~~�:~�0,
                "change_voice": f"^�PQ�0�0��p�g~�0{params.get('voice', '')} :~k���;u�\:~�R*":~�R�%",
            }
            return action_names.get(action, f"({�0g~s�]~�i�]~���="�a�: {action}")
        except Exception as e:
            return f"6{�0��s���p�g~s�]~�i�]~�\J0]~i�]~|�: {e}"
    
    def _switch_ship_mode(self, mode: str, reason: str = "") -> str:
        """]~b�]~|�]~�\R����0J�V��:~;S; ��HQ�h]~a�]~�0]0]~|�g~x�g~�[��e&"""
        import os
        mode_names = {
            "autonomous": "5{u� ��j���sPzl�w�", "user_first": "^� S �e���o���0i��0,
            "maintenance": "^��� ]~�\�0g~o��e�g~�0, "power_save": "^��Z ۆ�as��0, "safe": "^��0 (���n\�a�?�w�"
        }
        try:
            old_data = self._read_current_mode()
            old_mode = old_data.get("mode", "autonomous")
            
            new_state = {
                "mode": mode,
                "since": datetime.now().isoformat(),
                "override": True,
                "override_until": None,
                "updated": datetime.now().isoformat()
            }
            os.makedirs(os.path.dirname(self.SHIP_MODE_FILE), exist_ok=True)
            with open(self.SHIP_MODE_FILE, 'w', encoding='utf-8') as f:
                json.dump(new_state, f, ensure_ascii=False, indent=2)
            
            # ��e�A�t���,Px�
            try:
                with open(self.MODE_HISTORY_FILE, 'a', encoding='utf-8') as f:
                    f.write(json.dumps({
                        "from": old_mode, "to": mode, "reason": reason,
                        "source": "line", "timestamp": datetime.now().isoformat()
                    }, ensure_ascii=False) + "\n")
            except Exception:
                pass
            
            old_name = mode_names.get(old_mode, old_mode)
            new_name = mode_names.get(mode, mode)
            return f"^��X ]~b�]~|�]~Yr�0V�����_z��0n{old_name} �z�0{new_name}\n��0p: {reason}"
        except Exception as e:
            return f"6{�0]~b�]~|�]~Yr�0V����q�(��0 {e}"
    
    def _get_health_summary(self) -> str:
        """[��A�p�]~%P�g~y�]~"I0]~�0Q0��HQ�hg~uP�0g~m�g~y�]~;S0��e&"""
        try:
            if os.path.exists(self.HEALTH_HISTORY_FILE):
                with open(self.HEALTH_HISTORY_FILE, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                if lines:
                    h = json.loads(lines[-1].strip())
                    ts = h.get("timestamp", "")[:19]
                    result = [f"^�1U ]~%P�g~y��v����0({ts})"]
                    for c in h.get("checks", []):
                        icon = {"OK": "^��l", "WARN": "^��l", "CRITICAL": "^ॕ"}.get(c.get("status", ""), "{j�")
                        result.append(f"{icon} {c.get('name', '')}: {c.get('message', '')}")
                    return "\n".join(result)
        except Exception as e:
            return f"6{�0]~%P�g~y�?���~��RJ0]~i�]~|�: {e}"
        return "]~%P�g~y�]~�0�0g~�:~j�:~�0
    
    def _get_daily_log(self) -> str:
        """����_:~n�ʕj�l�w�L�e����_W0]~�i�]~|�g~�[��e&"""
        try:
            today_file = os.path.join(
                self.SHIPS_LOG_DIR, f"{datetime.now().strftime('%Y%m%d')}.jsonl"
            )
            if os.path.exists(today_file):
                with open(today_file, 'r', encoding='utf-8') as f:
                    entries = [json.loads(l.strip()) for l in f if l.strip()]
                if entries:
                    total = len(entries)
                    success = sum(1 for e in entries if e.get("success", True))
                    rate = round(success / total * 100, 1) if total else 0
                    return (
                        f"^�op ʕj�l�w�L�e����0{datetime.now().strftime('%Y/%m/%d')}\n"
                        f"f��`Z�W�
jq: {total}W�dgn"
                        f"��N�|���0 {rate}%\n"
                        f"[��A�p�: {entries[-1].get('type', '')}: {entries[-1].get('detail', '')[:40]}"
                    )
        except Exception as e:
            return f"6{�0ʕj�l�w�L�e����_J0]~i�]~|�: {e}"
        return "[�l�L�e�:~n�g~h�]~s�]~;S�:~j�:~�0
    
    def _what_did_i_do(self) -> str:
        """2~�_{���_:~j�:~k�:~�R�%�0�n�*�":~n�W�jm��0""
        try:
            today_file = os.path.join(
                self.SHIPS_LOG_DIR, f"{datetime.now().strftime('%Y%m%d')}.jsonl"
            )
            if os.path.exists(today_file):
                with open(today_file, 'r', encoding='utf-8') as f:
                    entries = [json.loads(l.strip()) for l in f if l.strip()]
                if entries:
                    total = len(entries)
                    success = sum(1 for e in entries if e.get("success", True))
                    rate = round(success / total * 100, 1) if total else 0
                    recent = entries[-3:]
                    recent_str = "2~�0.join(e.get("detail", "")[:20] for e in recent)
                    return (
                        f"����_:~o�{total}W��iZ�:~�0�%g~(�|�5"�0	��n+}:~o�{rate}%2~�0n"
                        f"[����0 {recent_str}"
                    )
        except Exception:
            pass
        return "����_:~o�:~~�:~����B�:~�R; :~j�:~�0H�2~�0�0g~���0g~X�Pzl�w�s�m�2~�0


# Webhookg~u�]~|�]~��0M�w���0
if __name__ == "__main__":
    print("LINE Bot Webhookg~u�]~|�]~��0g~�[u�w��� �:~~�:~�0..")
    print("]~4f�0]~�0 5000")
    print("Ctrl+C:~g�ۆ�am�b�")
    
    # ��p���0d�;uq:~]NI���]h�|����0��q�g~���S��0
    bot = LINEBot()
    
    # Webhookg~u�]~|�]~��0M�w���0
    bot.run_webhook_server(host="0.0.0.0", port=5000)
