import os
from pathlib import Path
from datetime import datetime

# BCNOFNe Base Directories
# コンテナ内では /app, ホスト開発時はプロジェクトルート
BASE_DIR = Path(os.getenv("BCNOFNe_BASE_DIR", Path(__file__).parent.parent.parent))

# Data Persistence Directory
# コンテナ内では /data, ホスト開発時はプロジェクトルート配下の data
default_data_dir = Path("/data") if os.path.exists("/data") else BASE_DIR / "data"
DATA_DIR = Path(os.getenv("BCNOFNe_DATA_DIR", default_data_dir))

# Sub-directories based on BCNOFNe v2.0.0 specifications
LOG_DIR = Path(os.getenv("BCNOFNe_LOG_DIR", DATA_DIR / "system_logs" / "BCNOFNe"))
DIARY_DIR = Path(os.getenv("BCNOFNe_DIARY_DIR", DATA_DIR / "diary"))
ENGINE_DATA_DIR = Path(os.getenv("BCNOFNe_ENGINE_DATA_DIR", DATA_DIR / "engine_data"))
CACHE_DIR = Path(os.getenv("BCNOFNe_CACHE_DIR", DATA_DIR / "cache"))
BROWSER_DATA_DIR = CACHE_DIR / "browser"
SCREENSHOTS_DIR = DATA_DIR / "screenshots"
BACKUP_DIR = DATA_DIR / "backups"
NAS_DIR = DATA_DIR / "archive"

# Credentials / Config
CONFIG_DIR = BASE_DIR / "config"
DOTENV_FILE = BASE_DIR / ".env"

# Specific State Files (Unified)
STATE_DIR = DATA_DIR / "state"
AI_STATE_FILE = STATE_DIR / "ai_state.json"
SHIP_MODE_FILE = STATE_DIR / "ship_mode.json"
MODE_HISTORY_FILE = STATE_DIR / "mode_history.jsonl"
HEALTH_HISTORY_FILE = STATE_DIR / "health_history.jsonl"
MOOD_LOG_FILE = STATE_DIR / "mood_log.jsonl"
SHIPS_LOG_DIR = STATE_DIR / "ships_log"

# Command Inbox
COMMAND_DIR = DATA_DIR / "commands"
INBOX_FILE = COMMAND_DIR / "inbox.jsonl"
HISTORY_DIR = COMMAND_DIR / "history"

# Goal History
GOAL_HISTORY_FILE = DATA_DIR / "memory" / "goal_history.jsonl"

def ensure_dirs():
    """必要なディレクトリが存在することを確認し、なければ作成する"""
    for d in [DATA_DIR, LOG_DIR, DIARY_DIR, ENGINE_DATA_DIR, CACHE_DIR,
              STATE_DIR, COMMAND_DIR, HISTORY_DIR, SHIPS_LOG_DIR,
              DATA_DIR / "memory"]:
        try:
            d.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            # 読み取り専用ファイルシステムで既に存在する場合は無視
            if e.errno == 30 and d.exists():
                continue
            raise
    
    # ship_mode.json が無ければ初期ファイルを作成
    if not SHIP_MODE_FILE.exists():
        try:
            import json as _json
            initial_mode = {
                "mode": "autonomous",
                "since": datetime.now().isoformat(),
                "override": False
            }
            with open(SHIP_MODE_FILE, 'w', encoding='utf-8') as f:
                _json.dump(initial_mode, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

def get_path(path_str):
    """文字列パスを Path オブジェクトに変換し、BASE_DIR / DATA_DIR 相対を考慮する"""
    p = Path(path_str)
    if p.is_absolute():
        return p
    # 相対パスの場合は DATA_DIR 基準とする
    return DATA_DIR / p
