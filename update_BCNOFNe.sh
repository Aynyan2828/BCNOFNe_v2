#!/bin/bash

# ==========================================================
# BCNOFNe_v2 Automatic Update Script
# ==========================================================
# リポジトリを最新のバージョン（タグ）に更新し、
# 依存関係のインストールとサービスの再起動を自動で行います。

# スクリプトの実行ディレクトリをリポジトリのルートとして設定
REPO_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$REPO_DIR"

echo "=== BCNOFNe Update Sequence Started: $(date) ==="

# リモートから最新情報を取得
echo "Fetching latest tags from origin..."
git fetch --all --tags --prune

# 最新のバージョンタグ（v*）を取得
LATEST_TAG=$(git tag -l "v*" | sort -V | tail -n1)

if [ -z "$LATEST_TAG" ]; then
    echo "No version tags found. Checking out main branch..."
    git checkout main
    git pull origin main
else
    # 現在のタグを取得
    CURRENT_TAG=$(git describe --tags --abbrev=0 2>/dev/null)
    echo "Current Version: ${CURRENT_TAG:-"None"}"
    echo "Latest Tag:      $LATEST_TAG"

    if [ "$CURRENT_TAG" != "$LATEST_TAG" ]; then
        echo "Updating to new version: $LATEST_TAG"
        git checkout "$LATEST_TAG"
    else
        echo "Success: Already on the latest version ($CURRENT_TAG)."
    fi
fi

# --- Python依存関係の更新 (ホスト側) ---
if [ -f "requirements.txt" ]; then
    echo "Updating Python dependencies (host)..."
    # ラズパイOS (Debian Bookworm以降) の PEP 668 対応として --break-system-packages を付与
    # 失敗しても Docker の更新を妨げないように || true を追加
    python3 -m pip install --upgrade -r requirements.txt --break-system-packages 2>/dev/null || echo "  -> Using existing host dependencies (Skip system-wide update)"
fi

# --- Docker Compose 運用の場合 ---
if [ -f "docker/compose.yml" ]; then
    echo "Docker Compose detected. Starting container update..."
    # docker-compose v2 (docker compose) か v1 (docker-compose) かを自動判定
    DOCKER_CMD="docker compose"
    if ! $DOCKER_CMD version >/dev/null 2>&1; then
        DOCKER_CMD="docker-compose"
    fi

    echo "  -> Building and restarting containers with $DOCKER_CMD..."
    # -f でファイルの場所を指定して実行
    $DOCKER_CMD -f docker/compose.yml up --build -d

    echo "  -> Cleaning up unused images..."
    docker image prune -f
    
    echo "Docker containers updated and running."
else
    # --- systemd 運用の場合 (フォールバック) ---
    SERVICES=(
        "autonomous-ai.service"
        "line-bot.service"
        "shipos-audio.service"
        "oled-fan-controller.service"
        "shipos-watchdog.service"
        "gui.service"
    )

    echo "Restarting system services..."
    for service in "${SERVICES[@]}"; do
        if systemctl list-unit-files "$service" >/dev/null 2>&1; then
            echo "  -> Restarting $service..."
            sudo systemctl restart "$service"
        else
            echo "  -> Skipping $service (Not found)"
        fi
    done
fi

echo "=== Update Process Completed Successfully ==="
