import os
import shutil

# 1. 整理
PROJECT_ROOT = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
SRC_DIR = os.path.join(PROJECT_ROOT, "src")

# すべての Python ファイルを一箇所 (src/) に集約し、ヌル文字を消す
def consolidate_and_clean():
    if not os.path.exists(SRC_DIR):
        os.makedirs(SRC_DIR)

    for root, dirs, files in os.walk(PROJECT_ROOT):
        # 自分のsrcフォルダは一旦無視して、外側のファイルを探す
        if SRC_DIR in root and root != SRC_DIR:
            # 内部のsrc/...はすべて外側のsrc/に移動
            for file in files:
                if file.endswith('.py'):
                    src_path = os.path.join(root, file)
                    dest_path = os.path.join(SRC_DIR, file)
                    clean_and_save(src_path, dest_path)
            continue
        
        # ルート階層のファイルを src/ に入れる
        if root == PROJECT_ROOT:
            for file in files:
                if file.endswith('.py'):
                    src_path = os.path.join(root, file)
                    dest_path = os.path.join(SRC_DIR, file)
                    clean_and_save(src_path, dest_path)

    # 最後に全体をもう一度チェック
    for root, dirs, files in os.walk(SRC_DIR):
        for file in files:
            if file.endswith('.py'):
                p = os.path.join(root, file)
                clean_and_save(p, p)

def clean_and_save(src, dest):
    try:
        with open(src, 'rb') as f:
            data = f.read()
        clean = data.replace(b'\x00', b'')
        text = clean.decode('utf-8', errors='replace')
        
        # 確実にディレクトリを作成
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        
        with open(dest, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print(f"Organized & Cleaned: {dest}")
    except Exception as e:
        print(f"Fail {src}: {e}")

if __name__ == "__main__":
    consolidate_and_clean()
