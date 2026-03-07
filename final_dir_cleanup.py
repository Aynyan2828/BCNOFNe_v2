import os
import shutil

# 整理
PROJECT_ROOT = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
SRC_DIR = os.path.join(PROJECT_ROOT, "src")

# 重複していることが明らかなディレクトリ
FOLDERS_TO_REMOVE_FROM_SRC = [
    'docker', 'docs', 'scripts', 'systemd', 'hardware', 'audio', 'config'
]

def clean_redundant_folders():
    if not os.path.exists(SRC_DIR):
        print("src/ not found. Nothing to do.")
        return

    # src/ 内の各ディレクトリをチェック
    for folder in FOLDERS_TO_REMOVE_FROM_SRC:
        target = os.path.join(SRC_DIR, folder)
        # もしルート直下にも同じフォルダがあるなら削除
        if os.path.exists(os.path.join(PROJECT_ROOT, folder)) and os.path.isdir(target):
            shutil.rmtree(target)
            print(f"Removed redundant folder: {target}")

    # src/src/ などの変な残骸があれば再度掃除
    nested_src = os.path.join(SRC_DIR, "src")
    if os.path.exists(nested_src):
        shutil.rmtree(nested_src)
        print("Removed nested src/src/ directory.")

if __name__ == "__main__":
    clean_redundant_folders()
