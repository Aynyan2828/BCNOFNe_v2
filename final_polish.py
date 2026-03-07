import os

def final_polish(path):
    try:
        with open(path, 'rb') as f:
            data = f.read()

        # 1. 先頭のゴミ (U+FFFD の UTF-8 バイト列) を削除
        # \xef\xbf\xbd は UTF-8 での ''
        while data.startswith(b'\xef\xbf\xbd'):
            data = data[3:]
        
        # 2. ヌル文字などは以前のスクリプトで消えているはずだが念のため
        data = data.replace(b'\x00', b'')

        # 3. テキストとして保存 (BOMなし UTF-8, LF)
        try:
            text = data.decode('utf-8')
        except:
            text = data.decode('utf-8', errors='replace')
        
        # 先頭にまだ変な文字があればトリム
        text = text.lstrip('\ufeff').lstrip('').lstrip()
        
        # 最初の行が #! で始まるように調整
        if not text.startswith('#') and '#!' in text:
            text = text[text.find('#!'):]

        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print(f"Polished: {path}")
    except Exception as e:
        print(f"Error {path}: {e}")

def main():
    root_dir = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo\src"
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.py'):
                final_polish(os.path.join(root, file))

if __name__ == "__main__":
    main()
