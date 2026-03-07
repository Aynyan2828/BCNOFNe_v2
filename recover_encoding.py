import os

def recover_mojibake(text):
    try:
        # 文字化けした文字列(Shift-JISとして解釈されている)を
        # Shift-JISのバイト列に戻し、それをUTF-8としてデコードする
        # これにより "繝｡繧､繝ｳ" -> bytes(E3 83 A1...) -> "メイン" となる
        return text.encode('shift-jis').decode('utf-8')
    except Exception:
        return text

def fix_all_files(root_dir):
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                try:
                    # 一度、現在の状態で読み込む
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # 復元を試みる
                    recovered = recover_mojibake(content)
                    
                    if recovered != content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(recovered)
                        print(f"Recovered: {file_path}")
                    else:
                        # UTF-8で読み込んだがShift-JIS成分が含まれている場合を想定
                        # latin-1(raw byte passage)で読み直して変換
                        with open(file_path, 'r', encoding='shift-jis') as f:
                            content_sjis = f.read()
                        recovered = recover_mojibake(content_sjis)
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(recovered)
                        print(f"Recovered (SJIS-read): {file_path}")
                        
                except Exception as e:
                    print(f"Error on {file_path}: {e}")

if __name__ == "__main__":
    target_repo = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
    fix_all_files(target_repo)
