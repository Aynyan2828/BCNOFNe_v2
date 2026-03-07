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

# Python依存関係の更新
if [ -f "requirements.txt" ]; then
    echo "Updating Python dependencies..."
    # ラズパイの環境に合わせて python3 -m pip を使用
    python3 -m pip install --upgrade -r requirements.txt
fi

# システムサービスの定義（さきほど確認した一覧）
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
    # サービスが存在し、アクティブな場合のみ再起動
    if systemctl list-unit-files "$service" >/dev/null 2>&1; then
        echo "  -> Restarting $service..."
        sudo systemctl restart "$service"
    else
        echo "  -> Skipping $service (Not found)"
    fi
done

echo "=== Update Process Completed Successfully ==="
