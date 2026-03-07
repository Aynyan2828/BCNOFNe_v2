import os

def replace_and_update(root_dir):
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                try:
                    # UTF-8で読み込んで置換し、UTF-8で保存する
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    new_content = content.replace('autonomous_ai_BCNOFNe_system', 'BCNOFNe_v2')
                    
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Updated: {file_path}")
                except Exception as e:
                    print(f"Error updating {file_path}: {e}")

if __name__ == "__main__":
    target_repo = r"c:\Users\PC USER\.gemini\antigravity\scratch\BCNOFNe_v2_repo"
    replace_and_update(target_repo)
