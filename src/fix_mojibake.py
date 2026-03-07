import os

def fix_encoding(root_dir):
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                try:
                    # 現在の文字化けした状態（恐らく Shift-JIS）で読み込む
                    with open(file_path, 'rb') as f:
                        raw_data = f.read()
                    
                    # Shift-JISとしてデコードを試みる
                    # (日本語環境のPowerShell Set-Contentは通常これを使用する)
                    text = raw_data.decode('shift-jis')
                    
                    # 正しいUTF-8として書き直す
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(text)
                    print(f"Fixed: {file_path}")
                except UnicodeDecodeError:
                    # すでにUTF-8で問題ない場合はスキップされる
                    print(f"Already UTF-8 or Error: {file_path}")
                except Exception as e:
                    print(f"Failed to fix {file_path}: {e}")

if __name__ == "__main__":
    target_repo = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
    fix_encoding(target_repo)
