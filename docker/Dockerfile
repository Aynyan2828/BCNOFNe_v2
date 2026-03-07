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
    i2c-tools \
    libjpeg-dev \
    zlib1g-dev \
    libfreetype6-dev \
    libgpiod2 \
    fonts-misaki \
    docker.io \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# 2. 実行ユーザーの作成 (非root)
RUN useradd -m -u 1000 pi
ENV PATH="/home/pi/.local/bin:${PATH}"
ENV PYTHONPATH="/app:/app/src"

WORKDIR /app

# 3. 依存関係のインストール
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Playwrightブラウザと依存関係のインストール
RUN playwright install --with-deps chromium

# whisper.cpp のビルドとインストール
RUN apt-get update && apt-get install -y --no-install-recommends git make cmake g++ wget && \
    git clone https://github.com/ggerganov/whisper.cpp.git /app/whisper.cpp && \
    cd /app/whisper.cpp && \
    cmake -B build && \
    cmake --build build --config Release -j 2 && \
    bash ./models/download-ggml-model.sh tiny && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# 4. アプリケーションコードのコピー
COPY . .

# 5. /data ディレクトリの作成と所有権の設定 (root権限で実行)
USER root
RUN mkdir -p /data/system_logs /data/diary /data/engine_data /data/cache /data/screenshots /data/backups /data/archive /data/state /data/commands /data/memory && \
    chown -R pi:pi /app /data

USER pi

# エントリポイントは各サービスで指定
CMD ["python", "src/main.py"]
