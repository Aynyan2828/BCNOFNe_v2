import os
import shutil

# 整理
PROJECT_ROOT = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
SRC_DIR = os.path.join(PROJECT_ROOT, "src")

def organize():
    # 1. 散らばっているファイルを src に強制集約
    for file in os.listdir(PROJECT_ROOT):
        if file.endswith('.py') and file not in ['final_cleanup.py', 'final_org.py', 'final_cleanup_v2.py']:
            source = os.path.join(PROJECT_ROOT, file)
            target = os.path.join(SRC_DIR, file)
            
            # src/... に移動。すでに存在する場合は上書き
            shutil.move(source, target)
            print(f"Moved: {file} -> src/")

    # 2. 変な入れ子 (src/src) もあれば解消
    nested_src = os.path.join(SRC_DIR, "src")
    if os.path.exists(nested_src):
        for root, dirs, files in os.walk(nested_src):
            for file in files:
                source = os.path.join(root, file)
                # ルートsrcに移動
                target = os.path.join(SRC_DIR, file)
                shutil.copy2(source, target)
        shutil.rmtree(nested_src)
        print("Removed nested src/src/ directory.")

    # 3. ヌル文字洗浄を src/ 内に再度実行
    for root, dirs, files in os.walk(SRC_DIR):
        for file in files:
            if file.endswith('.py'):
                path = os.path.join(root, file)
                with open(path, 'rb') as f:
                    data = f.read()
                clean = data.replace(b'\x00', b'')
                try:
                    text = clean.decode('utf-8')
                except:
                    text = clean.decode('utf-8', errors='replace')
                
                with open(path, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(text)

if __name__ == "__main__":
    organize()
