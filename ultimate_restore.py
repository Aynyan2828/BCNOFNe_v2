import os
import shutil

BACKUP_SRC = r"c:\Users\PC USER\.gemini\antigravity\scratch\autonomous_ai_BCNOFNe_system\src"
TARGET_SRC = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo\src"

def restore_clean_src():
    if not os.path.exists(BACKUP_SRC):
        print("Backup src not found!")
        return

    # 一旦、現在の src/ をバックアップ（念のため）
    # shutil.copytree(TARGET_SRC, TARGET_SRC + "_corrupted", dirs_exist_ok=True)

    # バックアップからファイルをコピーしつつ、内容を調整する
    for root, dirs, files in os.walk(BACKUP_SRC):
        for file in files:
            if file.endswith('.py'):
                src_path = os.path.join(root, file)
                # 相対パスを計算
                rel_path = os.path.relpath(src_path, BACKUP_SRC)
                dest_path = os.path.join(TARGET_SRC, rel_path)
                
                os.makedirs(os.path.dirname(dest_path), exist_ok=True)
                
                # 内容を読み込んでパス置換
                try:
                    with open(src_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # 以前のプロジェクト名を現在のものに置換
                    content = content.replace("autonomous_ai_BCNOFNe_system", "BCNOFNe_v2")
                    content = content.replace("autonomous_ai", "BCNOFNe_v2")
                    
                    # 保存 (UTF-8 LF)
                    with open(dest_path, 'w', encoding='utf-8', newline='\n') as f:
                        f.write(content)
                    print(f"Restored & Adjusted: {rel_path}")
                except Exception as e:
                    print(f"Error restoring {file}: {e}")

if __name__ == "__main__":
    restore_clean_src()
