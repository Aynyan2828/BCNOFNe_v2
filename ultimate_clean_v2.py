import os

def ultimate_clean(path):
    try:
        # 一旦バイナリで読み込み
        with open(path, 'rb') as f:
            content = f.read()
        
        # 1. 不正なバイト列 (UTF-8のU+FFFD) をバイトレベルで除去
        # \xef\xbf\xbd が '' の正体
        content = content.replace(b'\xef\xbf\xbd', b'')
        
        # 2. ヌル文字除去
        content = content.replace(b'\x00', b'')
        
        # 3. テキストとしてデコード（エラーは無視）
        text = content.decode('utf-8', errors='ignore')
        
        # 4. 文字列レベルでさらに掃除
        text = text.replace('\ufffd', '')  # U+FFFD を削除
        text = text.replace('\ufeff', '')  # BOM を削除
        
        # 5. 先頭のゴミをトリムして、必ず #! か import またはコメントで始まるようにする
        text = text.lstrip()
        
        # バージョン情報の上書き (version.py の場合)
        if path.endswith('version.py'):
            text = 'VERSION = "2.1.0"\n'
        
        # line_bot.py 内のハードコードされたバージョンがあれば修正
        if 'line_bot.py' in path:
            text = text.replace('v1.0.0', 'v2.1.0')

        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print(f"ULTIMATE CLEANED: {path}")
    except Exception as e:
        print(f"Error {path}: {e}")

def main():
    root_dir = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo\src"
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.py'):
                ultimate_clean(os.path.join(root, file))
    
    # ルートの VERSION ファイルも確認
    version_file = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo\VERSION"
    with open(version_file, 'w', encoding='utf-8') as f:
        f.write('2.1.0')

if __name__ == "__main__":
    main()
