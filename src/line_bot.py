#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Bot]~bg~x]~e]~|]~k
g~y]~i0:~]NI:~n0dz?]{%P!>YM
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

# .env]~C0g~d]~kg~[jm:~|:~
env_path = Path(__file__).parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    # cV]~N[0g~0if:~0
    load_dotenv("/home/pi/autonomous_ai/.env")
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import (
    MessageEvent, TextMessage, TextSendMessage,
    QuickReply, QuickReplyButton, MessageAction
)


class LINEBot:
    """LINE Bot g~o]~ig~y"""
    
    def __init__(
        self,
        channel_access_token: Optional[str] = None,
        channel_secret: Optional[str] = None,
        target_user_id: Optional[str] = None
    ):
        """
        Df`0
        
        Args:
            channel_access_token: LINE Channel Access Token
            channel_secret: LINE Channel Secret
            target_user_id: >YM;S0]~f]~|g~v]~|ID
        """
        self.channel_access_token = channel_access_token or os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
        self.channel_secret = channel_secret or os.getenv("LINE_CHANNEL_SECRET")
        self.target_user_id = target_user_id or os.getenv("LINE_TARGET_USER_ID")
        
        if not self.channel_access_token or not self.channel_secret:
            raise ValueError("LINE]h|0q:~ZthmXg~_; :~0*":~^S")
        
        self.line_bot_api = LineBotApi(self.channel_access_token)
        self.handler = WebhookHandler(self.channel_secret)
        
        # rebz*00ina]NRa0
        self.pending_confirmations = {}
        
        # LINEna_g~p>="a]~g~p0;S0]~K0]~k]~0FF00
        self.exec_log_enabled = os.getenv("LINE_EXEC_LOG_ENABLED", "false").lower() == "true"
        self._exec_log_timeout = None  # sN0`	y`0g~g~d]~g~bg~f]~0
    
    def send_message(self, message: str, user_id: Optional[str] = None) -> bool:
        """
        LINE]~a]~0]0]~|g~xg~^="a
        
        Args:
            message: >="a:~6TK]~a]~0]0]~|g~x
            user_id: >="a;S]~|g~v]~|ID0W kX :~j:~0t7;S0]~00g~i]~k]~(|0
            
        Returns:
            N|:~R%g~krue
        """
        try:
            target = user_id or self.target_user_id
            
            if not target:
                print("g~h]~i]~|: >="a;S]~|g~v]~|ID:~ZthmXg~_; :~0*":~^S")
                return False
            
            self.line_bot_api.push_message(
                target,
                TextSendMessage(text=message)
            )
            
            return True
            
        except Exception as e:
            print(f"LINE]~a]~0]0]~|g~x>="ag~h]~i]~|: {e}")
            return False
    
    def send_startup_notification(self) -> bool:
        """
        MwfYMg~^="a
        
        Returns:
            N|:~R%g~krue
        """
        message = f""">===> g~wg~y]~0Mw0

:~0F:~kg~0S2~"0o:~R%:~p:~0|0

MwXQ{: {datetime.now().strftime("%Yt%m[0dLe %H:%M:%S")}
g~y]~00g~g~y: [OK] AcxMw0
"""
        return self.send_message(message)
    
    def send_shutdown_notification(self, reason: str = ">Xxx0z0) -> bool:
        """
        ۆamb>YMg~^="a
        
        Args:
            reason: ۆamb0p
            
        Returns:
            N|:~R%g~krue
        """
        message = f"""[=] g~wg~y]~0ۆamb

:~0F:~kg~0S2~5"\Qh:~R%g~;S0

ۆambN0}: {datetime.now().strftime("%Yt%m[0dLe %H:%M:%S")}
ۆamb0p: {reason}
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
        na_g~pg~^="a
        
        Args:
            iteration: g~d]~0]~|g~w]~g]~s!j?w
            goal: ~hh:~n6n0
            commands: na_ :~nU0]~i]~0
            results: najuHQh
            
        Returns:
            N|:~R%g~krue
        """
        success_count = sum(1 for r in results if r.get("success", False))
        fail_count = len(results) - success_count
        
        message = f"""^b na_g~p #{iteration}

6n0 {goal}

na_U0]~i]~;uq: {len(commands)}
({0N|: {success_count}
6{0q(0 {fail_count}

N0}: {datetime.now().strftime("%H:%M:%S")}
"""
        return self.send_message(message)
    
    def send_status(self, status_message: str) -> bool:
        """
        Om:~0awYMg~HINE:~k>="a
        
        Args:
            status_message: v]N]~0]0]~|g~x0N~0 "zs na_xm: ]~C0g~d]~k(t000
            
        Returns:
            N|:~R%g~krue
        """
        return self.send_message(status_message)
    
    def is_exec_log_enabled(self) -> bool:
        """
        LINEna_g~p>="a:~h`	y:~]N0g~g]~0Q00NxN0`	yo~"a|0
        
        Returns:
            [Yrg:~jg~krue
        """
        import time
        if self._exec_log_timeout and time.time() < self._exec_log_timeout:
            return True
        if self._exec_log_timeout and time.time() >= self._exec_log_timeout:
            self._exec_log_timeout = None  # g~g~d]~g~bg~f]~0
        return self.exec_log_enabled
    
    def send_error_notification(self, error_message: str) -> bool:
        """
        g~h]~i]~|>YMg~^="a
        
        Args:
            error_message: g~h]~i]~|]~a]~0]0]~|g~x
            
        Returns:
            N|:~R%g~krue
        """
        message = f"""{00g~h]~i]~|z0

{error_message}

znQ{: {datetime.now().strftime("%Yt%m[0dLe %H:%M:%S")}
"""
        return self.send_message(message)
    
    def send_memory_summary(self, summary: str) -> bool:
        """
        ]~a]~b]~j+"t0R>="a
        
        Args:
            summary: ]~a]~b]~j:~n+"t0
            
        Returns:
            N|:~R%g~krue
        """
        # LINE:~nA0msqv!Ǉ~"a|W`g5000A0mf|0
        if len(summary) > 4900:
            summary = summary[:4900] + "..."
        
        message = f"^T{ ]~a]~b]~jg~u]~i]~|\n\n{summary}"
        return self.send_message(message)
    
    def send_cost_alert(
        self,
        current_cost: float,
        threshold: float,
        alert_level: str = "Uh0
    ) -> bool:
        """
        g~sg~y]~;SD0]~i]~|]~;SR>="a
        
        Args:
            current_cost: ~hh:~ng~sg~y]~(|N000
            threshold: ~߆d0N000
            alert_level: g~b]~i]~|]~;S]~6T
            
        Returns:
            N|:~R%g~krue
        """
        icons = {
            "Uh0: "{00,
            "f;0: "^7W",
            "ۆamb": "^\"
        }
        icon = icons.get(alert_level, "{00)
        
        message = f"""{icon} g~sg~y]~;SD0]~i]~|]~0 {alert_level}

APIhA6T2 ~߆d:~kUe :~~:~R%

~hh:~ng~sg~y]~0 e{current_cost:.2f}
~߆d: e{threshold:.2f}

{datetime.now().strftime("%Yt%m[0dLe %H:%M:%S")}
"""
        return self.send_message(message)
    
    def request_billing_confirmation(
        self,
        action_description: str,
        estimated_cost: float,
        confirmation_id: str
    ) -> bool:
        """
        rebz*g~og~hg~y]~;SR>="a
        
        Args:
            action_description: g~bg~og~w]~g]~s:~nlO0
            estimated_cost: ri*Bg~U0g~y]~(|N000
            confirmation_id: Rz]D
            
        Returns:
            N|:~R%g~krue
        """
        try:
            message = f"""^x rebz0

es]N0g~bg~og~w]~g]~sg~nna_ :~~:~6T?

g~bg~og~w]~g]~s: {action_description}
ri*Bg~U0g~y]~0 e{estimated_cost:.2f}

100{e0!"ame2 :~j:~0t7;S0jO0]~c]~sg~{]~k:~L:~~:~6T0
"""
            
            # g~og~d]~0Q0]~j]~Rg~d]~aa0]~sg~[}	
            quick_reply = QuickReply(items=[
                QuickReplyButton(action=MessageAction(label="({0q?o", text=f"q?o:{confirmation_id}")),
                QuickReplyButton(action=MessageAction(label="6{0ኞQ", text=f"ኞQ:{confirmation_id}"))
            ])
            
            self.line_bot_api.push_message(
                self.target_user_id,
                TextSendMessage(text=message, quick_reply=quick_reply)
            )
            
            # 0ina]NR,Px
            self.pending_confirmations[confirmation_id] = {
                "action": action_description,
                "cost": estimated_cost,
                "timestamp": datetime.now().isoformat()
            }
            
            return True
            
        except Exception as e:
            print(f"rebzW="ag~h]~i]~|: {e}")
            return False
    
    def create_webhook_app(self) -> Flask:
        """
        Webhookh:~nFlaskg~b]~Rg~CR}a0
        
        Returns:
            Flaskg~b]~R
        """
        app = Flask(__name__)
        
        @app.route("/webhook", methods=['POST'])
        def webhook():
            # r7dah|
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
            
            # rebz*0"ameR]~"I0]~0Q0
            if text.startswith("q?o:") or text.startswith("ኞQ:"):
                confirmation_id = text.split(":", 1)[1]
                response = "q?o" if text.startswith("q?o:") else "ኞQ"
                
                if confirmation_id in self.pending_confirmations:
                    # RzTuHQhg~CROfmGP|N(c:~n]~bg~x]~e]~|]~k:~]NI?00:~g:~*Kg~;Sg":~k00
                    self._save_confirmation_result(confirmation_id, response)
                    
                    reply_text = f"[OK] {response}:~R%g~0 if response == "q?o" else f"[NG] {response}:~R%g~0
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=reply_text)
                    )
                else:
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="[!] Rz]D:~Ztf]N%:~]NIg~0:~0)
                    )
            else:
                # ڏye:~jg~s]~i]~\R]~"I0]~0Q0
                if text in ["ۆamb", "g~y]~;S0]~0, "stop", "STOP"]:
                    # AIg~h]~|g~xg~g]~s]~;SRۆamb
                    result = self._stop_ai_service()
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=result)
                    )
                elif text in ["WU^", "Mw0, "start", "START", "g~yg~]~|]~0]:
                    # AIg~h]~|g~xg~g]~s]~;SRMw0
                    result = self._start_ai_service()
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=result)
                    )
                elif text in ["v0, "g~y]~00g~g~y", "status", "STATUS"]:
                    # AIg~h]~|g~xg~g]~s]~;S0v]NRRz0
                    result = self._check_ai_service_status()
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=result)
                    )
                elif text.lower() in ["log on", "]~mg~pon", "]~mg~pg~j]~s"]:
                    # LINEna_g~pg~CRxN0`	yS|000O00
                    import time as _time
                    self._exec_log_timeout = _time.time() + 1800
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="^b LINEna_g~pg~000O[Yrg:~k:~R*":~R%2~0na	y:~k:~6TK:~k:~o2~fuog off2~*!>="a:~R; :~
N%:~2~0)
                    )
                elif text.lower() in ["log off", "]~mg~poff", "]~mg~pg~j]~0]:
                    # LINEna_g~pg~$X%	y0
                    self._exec_log_timeout = None
                    self.exec_log_enabled = False
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="^b LINEna_g~pg~$X%	y:~k:~R*":~R%2~0)
                    )
                
                # === shipOS g~s]~i]~0===
                elif text.lower().startswith("mode ") or text.startswith("]~b]~|]~0"):
                    mode_name = text.split(" ", 1)[1].strip().lower()
                    mode_map = {
                        "j0: "autonomous", "ʕjlw": "autonomous", "sail": "autonomous",
                        "]~f]~|g~v]~|": "user_first", "eo": "user_first", "port": "user_first",
                        "]~a]~s]~0: "maintenance", "]~\0g~o": "maintenance", "dock": "maintenance",
                        "50]	0: "power_save", "ۆas0: "power_save", "anchor": "power_save",
                        "g~{]~|]~0: "safe", "(n\": "safe", "sos": "safe",
                    }
                    resolved = mode_map.get(mode_name, mode_name)
                    valid_modes = ["autonomous", "user_first", "maintenance", "power_save", "safe"]
                    if resolved in valid_modes:
                        result = self._switch_ship_mode(resolved, "LINESZ0]")
                        self.line_bot_api.reply_message(
                            event.reply_token, TextSendMessage(text=result))
                    else:
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=f"{00s0:~j]~b]~|]~0 {mode_name}\n[Yrg: autonomous/user_first/maintenance/power_save/safe"))
                
                elif text in ["]~%Pg~y", "health", "ۆew"]:
                    result = self._get_health_summary()
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["ʕjlwLe0, "Le0, "logbook"]:
                    result = self._get_daily_log()
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["_:~j:~k:~R%", "_ :~0, "today"]:
                    result = self._what_did_i_do()
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                # === spg~s]~i]~0===
                elif text.startswith("q:~R;  ") or text.startswith("say "):
                    speak_text = text.split(" ", 1)[1].strip()
                    result = self._audio_command("speak", {"text": speak_text})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["]~n]~|]~0, "mute"]:
                    result = self._audio_command("monologue_mute", {})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["]~n]~|]~gcd", "unmute"]:
                    result = self._audio_command("monologue_unmute", {})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text in ["m:~s", "vsjm:~s", "read status"]:
                    result = self._audio_command("status_read", {})
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=result))
                
                elif text.startswith("p ") or text.startswith("voice "):
                    voice_name = text.split(" ", 1)[1].strip().lower()
                    valid_voices = ["alloy", "echo", "fable", "onyx", "nova", "shimmer"]
                    if voice_name in valid_voices:
                        result = self._audio_command("change_voice", {"voice": voice_name})
                        self.line_bot_api.reply_message(
                            event.reply_token, TextSendMessage(text=result))
                    else:
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=f"{00s0:~jp: {voice_name}\n[Yrg: {', '.join(valid_voices)}"))
                
                elif text in ["sp]~%P]~0, "voice help"]:
                    help_text = (
                        "^w spg~s]~i]~bxg\n\n"
                        "2~Ztiq:~R;  3{2~BW0 0nX0g~mg~y]~;SRm:~s\n"
                        "2~_]~e]~|]~;SBW0 lg~Xhg~%Ab\n"
                        "2~_]~e]~|]~gcd2~BW0 lg~Xhg~0:kn"
                        "2~Ztjm:~s2~BW0 g~wg~y]~0v]NRm:~s\n"
                        "2~`cp nova2~BW0 pg~d;u\\n"
                        "  (alloy/echo/fable/onyx/nova/shimmer)"
                    )
                    self.line_bot_api.reply_message(
                        event.reply_token, TextSendMessage(text=help_text))
                
                elif text in ["]~b]~|]~0, "mode"]:
                    mode_data = self._read_current_mode()
                    mode_names = {
                        "autonomous": ">===> jsPzlw", "user_first": "[PORT] eo0i0,
                        "maintenance": "{DOCK} ]~\0g~oeg~0, "power_save": "--- ۆas0, "safe": "!!! (n\a?w"}
                    name = mode_names.get(mode_data.get("mode", ""), mode_data.get("mode", ""))
                    since = mode_data.get("since", "")[:19]
                    override = "0WqL0]~|]~0]~ig~d]~bxm00 if mode_data.get("override") else ""
                    self.line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text=f"~hh:~n]~b]~|]~0 {name}\nSg0 {since}\n{override}"))
                
                else:
                    # e	7^hneg~a0
                    event_type = self._classify_input(text)
                    self._save_event(event_type, text, event.source.user_id)
                    
                    if event_type == "query":
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=">> 0gc2~"0g~yg~]~|2~0`":~n:~Ztj:~yg~]Ng~"%g~0%:~h0%:~h:~c:~f2~0)
                        )
                    else:
                        self.line_bot_api.reply_message(
                            event.reply_token,
                            TextSendMessage(text=f">> g~;Sg~;S"0g~yg~]~|05" w:~Rʕjog~[hmX :~n0:~00n\n[NAV] 6n'0Ma: {text}")
                        )
        
        return app
    
    def _save_confirmation_result(self, confirmation_id: str, response: str):
        """
        RzTuHQhg~CROfm0
        
        Args:
            confirmation_id: Rz]D
            response: "am|hq?o/ኞQ00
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
        e	^0g~mg~y]~;SR^nedX&g~0
        
        Args:
            text: ]~f]~|g~v]~|:~ne	^0g~mg~y]~0
            
        Returns:
            "query" or "goal"
        """
        # ɖj`
N0g~]~|]~s0WmcpRah~00
        query_patterns = [
            r'[?0Ik',                    # 'Ydf
            r'((6T4":~f|:~ :~;S; )',         # (6T4":~f{
            r'(iL~aLsxi|if)',          # iL<ys{
            r'^(`:~j:~k|:~jg~0',           # 0
            r'^(:~0%|:~i:~Pp|:~g~0',     # 'Yd0
            r'(:~y:~f|:~RI:~y:~f)',         # :~y:~f{
            r'(:~i:~0:~ig~!|:~ig~0',       # :~i:~0s{
            r'(:~0K|:~j:~;:~g:~*K)\s*[?0Ik',  # ?o7fɖj`0
            r'(:~h:~o|:~c:~f`:~c:~f:~j:~k)',   # Y~iɖj`0
            r'(N|U)',              # N]~{U
            r'(g~
Ng~_Oe:~c:~f|:~R%:~f)',   # Oe!Pbz0
        ]
        
        text_stripped = text.strip()
        
        for pattern in query_patterns:
            if re.search(pattern, text_stripped):
                return "query"
        
        # Om:~00g~mg~y]~(|00A0m]{eswQ|\0;}db:~g:~j:~NL:~pɖj`WNvh:~0
        if len(text_stripped) <= 10 and not re.search(r'(:~R; |:~RM|:~^H|:~6TK)$', text_stripped):
            return "query"
        
        return "goal"
    
    def _save_event(self, event_type: str, text: str, user_id: str):
        """
        g~d]~6T]~;SRg~d]~s]~a0g~og~y:~heAt:~kOfm0
        
        Args:
            event_type: "query" or "goal"
            text: ]~0O0g~y]~0
            user_id: ]~f]~|g~v]~|ID
        """
        event_data = {
            "type": event_type,
            "text": text,
            "user_id": user_id,
            "timestamp": datetime.now().isoformat()
        }
        
        # 1) g~d]~s]~a0g~og~y:~k}GP|W`f0O0]~e]~|00
        inbox_file = "/home/pi/autonomous_ai/commands/inbox.jsonl"
        os.makedirs(os.path.dirname(inbox_file), exist_ok=True)
        
        with open(inbox_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(event_data, ensure_ascii=False) + "\n")
        
        # 2) LxXqeAt:~kOfm0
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
        ]~f]~|g~v]~|g~s]~i]~\ROfmGP|N~hZHTh00
        
        Args:
            command: g~s]~i]~0
            user_id: ]~f]~|g~v]~|ID
        """
        # Ap:~Rg~d]~6T]~WZ
N0Ofm0
        self._save_event("goal", command, user_id)
    
    def _stop_ai_service(self) -> str:
        """
        AIg~h]~|g~xg~g]~s]~;SW0]~|]~[0g~%Ab
        
        Returns:
            HQh]~a]~0]0]~|g~x
        """
        try:
            result = subprocess.run(
                ["sudo", "systemctl", "stop", "autonomous-ai.service"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                return "zy00AIg~h]~|g~xg~g]~s]~;SRۆamb:~R*":~R%\n\nWU^:~6TK:~k:~o2~`0]N*!>="a:~R; :~
N%:~2~0
            else:
                return f"{00ۆamb:~kq(R :~~:~R%\n\ng~h]~i]~|: {result.stderr}"
        except Exception as e:
            return f"6{0g~h]~i]~|:~j1Sn :~~:~R%: {str(e)}"
    
    def _start_ai_service(self) -> str:
        """
        AIg~h]~|g~xg~g]~s]~;SW0]~|]~[0g~[uw0
        
        Returns:
            HQh]~a]~0]0]~|g~x
        """
        try:
            result = subprocess.run(
                ["sudo", "systemctl", "start", "autonomous-ai.service"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                return "^kV AIg~h]~|g~xg~g]~s]~;SRMw :~~:~R%\n\n(pX~_!Bz}aRSg]N :~~:~6T0
            else:
                return f"{00Mw!q(R :~~:~R%\n\ng~h]~i]~|: {result.stderr}"
        except Exception as e:
            return f"6{0g~h]~i]~|:~j1Sn :~~:~R%: {str(e)}"
    
    def _check_ai_service_status(self) -> str:
        """
        AIg~h]~|g~xg~g]~s]~;SW0]~|]~[0:~nv]NRRz0
        
        Returns:
            v]N]~0]0]~|g~x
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
                return "({0AIg~h]~|g~xg~g]~s]~0 ^|:Xxm\n\nۆamb:~6TK:~k:~o2~`%Ab2~*!>="a:~R; :~
N%:~2~0
            elif status == "inactive":
                return "zy00AIg~h]~|g~xg~g]~s]~0 ۆambsm\n\nMw&g~]N!:~o2~`0]N*!>="a:~R; :~
N%:~2~0
            else:
                return f"{00AIg~h]~|g~xg~g]~s]~0 {status}\n\nsp:~o]~mg~pg~$Xbz* :~f:~
N%:~2~0
        except Exception as e:
            return f"6{0vrbz*J0]~i]~|: {str(e)}"
    
    def run_webhook_server(self, host: str = "0.0.0.0", port: int = 5000):
        """
        Webhookg~u]~|]~0g~[uw0
        
        Args:
            host: ]~^[0]~0
            port: ]~4f0]~0
        """
        app = self.create_webhook_app()
        app.run(host=host, port=port)
    
    # === shipOS >c3z]~ag~}]~00 ===
    
    SHIP_MODE_FILE = "/home/pi/autonomous_ai/state/ship_mode.json"
    MODE_HISTORY_FILE = "/home/pi/autonomous_ai/state/mode_history.jsonl"
    HEALTH_HISTORY_FILE = "/home/pi/autonomous_ai/state/health_history.jsonl"
    SHIPS_LOG_DIR = "/home/pi/autonomous_ai/state/ships_log"
    
    def _read_current_mode(self) -> dict:
        """~hh:~n]~b]~|]~偾a]NRm:~?`J"""
        try:
            if os.path.exists(self.SHIP_MODE_FILE):
                with open(self.SHIP_MODE_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        return {"mode": "autonomous", "since": "", "override": False}
    
    AUDIO_CMD_FILE = "/tmp/shipos_audio_cmd.json"
    
    def _audio_command(self, action: str, params: dict) -> str:
        """spg~u]~`Y0g~y]~0:~kg~s]~i]~\R>="a0;S0g~ag~d]~k]~6T0g~yIPC00""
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
                "speak": "^w m:~sg~s]~i]~\R>="a:~R*":~R%",
                "monologue_mute": "^ lg~Xhg~uP]~e]~|]~;S :~~:~R%",
                "monologue_unmute": "^w lg~Xhg~0]N :~~:~R%",
                "status_read": "^b vsjm:~sg~^U^ˇ]N :~~:~0,
                "change_voice": f"^PQ00pg~0{params.get('voice', '')} :~k;u\:~R*":~R%",
            }
            return action_names.get(action, f"({0g~s]~i]~="a: {action}")
        except Exception as e:
            return f"6{0spg~s]~i]~\J0]~i]~|: {e}"
    
    def _switch_ship_mode(self, mode: str, reason: str = "") -> str:
        """]~b]~|]~\R0JV:~;S; HQh]~a]~0]0]~|g~xg~[e&"""
        import os
        mode_names = {
            "autonomous": "5{u jsPzlw", "user_first": "^ S eo0i0,
            "maintenance": "^ ]~\0g~oeg~0, "power_save": "^Z ۆas0, "safe": "^0 (n\a?w"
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
            
            # eAt,Px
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
            return f"^X ]~b]~|]~Yr0V_z0n{old_name} z0{new_name}\n0p: {reason}"
        except Exception as e:
            return f"6{0]~b]~|]~Yr0Vq(0 {e}"
    
    def _get_health_summary(self) -> str:
        """[Ap]~%Pg~y]~"I0]~0Q0HQhg~uP0g~mg~y]~;S0e&"""
        try:
            if os.path.exists(self.HEALTH_HISTORY_FILE):
                with open(self.HEALTH_HISTORY_FILE, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                if lines:
                    h = json.loads(lines[-1].strip())
                    ts = h.get("timestamp", "")[:19]
                    result = [f"^1U ]~%Pg~yv0({ts})"]
                    for c in h.get("checks", []):
                        icon = {"OK": "^l", "WARN": "^l", "CRITICAL": "^ॕ"}.get(c.get("status", ""), "{j")
                        result.append(f"{icon} {c.get('name', '')}: {c.get('message', '')}")
                    return "\n".join(result)
        except Exception as e:
            return f"6{0]~%Pg~y?~RJ0]~i]~|: {e}"
        return "]~%Pg~y]~00g~:~j:~0
    
    def _get_daily_log(self) -> str:
        """_:~nʕjlwLe_W0]~i]~|g~[e&"""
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
                        f"^op ʕjlwLe0{datetime.now().strftime('%Y/%m/%d')}\n"
                        f"f`ZW
jq: {total}Wdgn"
                        f"N|0 {rate}%\n"
                        f"[Ap: {entries[-1].get('type', '')}: {entries[-1].get('detail', '')[:40]}"
                    )
        except Exception as e:
            return f"6{0ʕjlwLe_J0]~i]~|: {e}"
        return "[lLe:~ng~h]~s]~;S:~j:~0
    
    def _what_did_i_do(self) -> str:
        """2~_{_:~j:~k:~R%0n*":~nWjm0""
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
                    recent_str = "2~0.join(e.get("detail", "")[:20] for e in recent)
                    return (
                        f"_:~o{total}WiZ:~0%g~(|5"0	n+}:~o{rate}%2~0n"
                        f"[0 {recent_str}"
                    )
        except Exception:
            pass
        return "_:~o:~~:~B:~R; :~j:~0H2~00g~0g~XPzlwsm2~0


# Webhookg~u]~|]~0Mw0
if __name__ == "__main__":
    print("LINE Bot Webhookg~u]~|]~0g~[uw :~~:~0..")
    print("]~4f0]~0 5000")
    print("Ctrl+C:~gۆamb")
    
    # p0d;uq:~]NI]h|0qg~S0
    bot = LINEBot()
    
    # Webhookg~u]~|]~0Mw0
    bot.run_webhook_server(host="0.0.0.0", port=5000)
