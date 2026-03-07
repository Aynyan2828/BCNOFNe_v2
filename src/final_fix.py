import os

def fix_binary(file_path):
    try:
        # バイナリで一括読み込み
        with open(file_path, 'rb') as f:
            data = f.read()
        
        # もしShift-JISで書き込まれた実体がUTF-8のバイト列そのものなら、
        # そのままUTF-8としてデコードできるはず。
        # 0x00などを掃除してから試す。
        try:
            # 1. 直接UTF-8デコードを試みる
            text = data.decode('utf-8')
            return text
        except UnicodeDecodeError:
            # 2. もしShift-JISとして書き込まれている(PowerShell Set-Content default)なら、
            # 文字列として読み込んで、その文字の Shift-JIS バイト値が、本来の UTF-8 だったとみなす
            try:
                text_sjis = data.decode('shift-jis')
                # 繝｡繧､繝ｳ などの文字が含まれる文字列。
                # それを再びShift-JISのバイト(E3 83 A1...)に戻して、UTF-8としてデコード
                # エラーが出る文字は無視する
                return text_sjis.encode('shift-jis', errors='ignore').decode('utf-8', errors='replace')
            except Exception:
                return data.decode('utf-8', errors='replace')
            
    except Exception as e:
        print(f"Final error on {file_path}: {e}")
        return None

def main():
    root_dir = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.md'):
                path = os.path.join(root, file)
                fixed_text = fix_binary(path)
                if fixed_text:
                    with open(path, 'w', encoding='utf-8') as f:
                        f.write(fixed_text)
                    print(f"Done: {path}")

if __name__ == "__main__":
    main()
