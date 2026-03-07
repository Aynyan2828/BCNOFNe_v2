import os

def clean_file(path):
    try:
        with open(path, 'rb') as f:
            data = f.read()
        
        # ヌル文字を徹底除去
        clean_data = data.replace(b'\x00', b'')
        
        # UTF-8として読み込み、一旦テキスト化
        try:
            text = clean_data.decode('utf-8')
        except:
            # 失敗した場合は壊れた部分を置換
            text = clean_data.decode('utf-8', errors='replace')
        
        # 再び UTF-8 (LF) で書き込み
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print(f"Cleaned: {path}")
    except Exception as e:
        print(f"Error {path}: {e}")

def main():
    # リポジトリ直下の .py, .md も対象にする
    root_dir = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
    for root, dirs, files in os.walk(root_dir):
        # .gitなどは無視
        if '.git' in root: continue
        
        for file in files:
            if file.endswith('.py') or file.endswith('.md'):
                clean_file(os.path.join(root, file))

if __name__ == "__main__":
    main()
