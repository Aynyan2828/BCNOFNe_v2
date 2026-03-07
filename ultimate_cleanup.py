import os

def thorough_cleanup(file_path):
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
        
        # 1. すべてのヌル文字（\x00）を削除し、Windows独自のゴミを一掃
        clean_data = data.replace(b'\x00', b'')
        
        # 2. UTF-8として読み込みを試みる
        try:
            text = clean_data.decode('utf-8')
            return text
        except UnicodeDecodeError:
            # Shift-JISなど間違った解釈で書き込まれた結果なら、
            # 再デコードを試みるが、基本的にはヌル削除だけでOKなはず
            return clean_data.decode('utf-8', errors='replace')
            
    except Exception as e:
        print(f"Cleanup error on {file_path}: {e}")
        return None

def main():
    root_dir = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo\src"
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.py') or file.endswith('.md'):
                path = os.path.join(root, file)
                text = thorough_cleanup(path)
                if text:
                    with open(path, 'w', encoding='utf-8', newline='\n') as f:
                        f.write(text)
                    print(f"Restored & Cleaned: {path}")

if __name__ == "__main__":
    main()
