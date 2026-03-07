#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Bot 管理モジュール
システムの状態通知や、LINEからのコマンド入力を受け取ります。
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

# .envファイルを読み込む
env_path = Path(__file__).parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    # 存在しない場合のフォールバック
    load_dotenv("/home/pi/BCNOFNe_v2/.env")

from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import (
    MessageEvent, TextMessage, TextSendMessage,
    QuickReply, QuickReplyButton, MessageAction
)


class LINEBot:
    """LINE Bot クラス"""
    
    def __init__(
        self,
        channel_access_token: Optional[str] = None,
        channel_secret: Optional[str] = None,
        target_user_id: Optional[str] = None
    ):
        """
        初期化
        """
        self.channel_access_token = channel_access_token or os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
        self.channel_secret = channel_secret or os.getenv("LINE_CHANNEL_SECRET")
        self.target_user_id = target_user_id or os.getenv("LINE_TARGET_USER_ID")
        
        if not self.channel_access_token or not self.channel_secret:
            raise ValueError("LINE Channel Access Token または Channel Secret が設定されていません")
        
        self.line_bot_api = LineBotApi(self.channel_access_token)
        self.handler = WebhookHandler(self.channel_secret)
        
        self.pending_confirmations = {}
        self.exec_log_enabled = os.getenv("LINE_EXEC_LOG_ENABLED", "false").lower() == "true"
        self._exec_log_timeout = None

    def send_message(self, message: str, user_id: Optional[str] = None) -> bool:
        """メッセージ送信"""
        try:
            target = user_id or self.target_user_id
            if not target:
                print("エラー: 送信先ユーザーIDが設定されていません")
                return False
            self.line_bot_api.push_message(target, TextSendMessage(text=message))
            return True
        except Exception as e:
            print(f"LINEメッセージ送信エラー: {e}")
            return False

    def send_startup_notification(self) -> bool:
        """起動通知"""
        message = f"【システム起動】\n\n正常にシステムが開始されました。\n\n起動時間: {datetime.now().strftime('%Y/%m/%d %H:%M:%S')}\n状態: [OK]"
        return self.send_message(message)

    def send_shutdown_notification(self, reason: str = "手動停止") -> bool:
        """終了通知"""
        message = f"【システム終了】\n\nシステムを停止します。\n\n終了時間: {datetime.now().strftime('%Y/%m/%d %H:%M:%S')}\n理由: {reason}"
        return self.send_message(message)

    def create_webhook_app(self) -> Flask:
        """Webhook用Flaskアプリ作成"""
        app = Flask(__name__)
        
        @app.route("/webhook", methods=['POST'])
        def webhook():
            signature = request.headers.get('X-Line-Signature', '')
            body = request.get_data(as_text=True)
            try:
                self.handler.handle(body, signature)
            except InvalidSignatureError:
                abort(400)
            return 'OK'
        
        @self.handler.add(MessageEvent, message=TextMessage)
        def handle_message(event):
            text = event.message.text
            if text in ["終了", "停止", "stop"]:
                self.line_bot_api.reply_message(event.reply_token, TextSendMessage(text="システムを停止します。"))
            elif text in ["起動", "開始", "start"]:
                self.line_bot_api.reply_message(event.reply_token, TextSendMessage(text="システムを開始します。"))
            elif text in ["状態", "status"]:
                self.line_bot_api.reply_message(event.reply_token, TextSendMessage(text="システム稼働中。"))
            elif text in ["バージョン", "version"]:
                from version import get_full_version_string
                self.line_bot_api.reply_message(event.reply_token, TextSendMessage(text=get_full_version_string()))
            else:
                self.line_bot_api.reply_message(event.reply_token, TextSendMessage(text=f"受信完了: {text}"))
        return app

    def run_webhook_server(self, host: str = "0.0.0.0", port: int = 5000):
        """Webhookサーバー実行"""
        app = self.create_webhook_app()
        app.run(host=host, port=port)

# Gunicorn などのために app を公開
if __name__ == "__main__":
    bot = LINEBot()
    bot.run_webhook_server()
else:
    # Flaskアプリとして初期化
    bot_instance = LINEBot()
    app = bot_instance.create_webhook_app()
