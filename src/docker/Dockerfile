# BCNOFNe v2.0.0 Base Dockerfile (ARM64 Optimized)
FROM python:3.11-slim-bookworm

# 1. システム依存関係のインストール
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    sox \
    alsa-utils \
    libasound2-dev \
    gcc \
    python3-dev \
    curl \
    ca-certificates \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# 2. 実行ユーザーの作成 (非root)
RUN useradd -m -u 1000 pi
ENV PATH="/home/pi/.local/bin:${PATH}"
ENV PYTHONPATH="/app/src"

WORKDIR /app

# 3. 依存関係のインストール
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Playwrightブラウザと依存関係のインストール
# ARM64ではパッケージ版のchromiumを使う方が安定する場合もありますが、
# ここではplaywright標準の方法を試みます。
RUN playwright install --with-deps chromium

# 4. アプリケーションコードのコピー
COPY . .

# 5. /data ディレクトリの作成と所有権の設定 (root権限で実行)
USER root
RUN mkdir -p /data/system_logs /data/diary /data/engine_data /data/cache /data/screenshots /data/backups /data/archive /data/state /data/commands && \
    chown -R pi:pi /app /data

USER pi

# エントリポイントは各サービスで指定
CMD ["python", "src/main.py"]
