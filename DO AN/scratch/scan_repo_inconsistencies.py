import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

root_dir = r'd:\Ai\BD2\DO AN'

for root, dirs, files in os.walk(root_dir):
    # skip .git, venv, node_modules, .cache, .gemini, etc.
    if any(p in root for p in ['.git', 'venv', 'node_modules', '__pycache__', '.pytest_cache']):
        continue
    for f in files:
        if f.endswith(('.md', '.qmd', '.py', '.html', '.js', '.json', '.txt')):
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                    content = fp.read()
                matches = []
                if 'trễ hẹn' in content:
                    matches.append(f"trễ hẹn ({content.count('trễ hẹn')})")
                if 'Dữ Liệu Lớn Trong Kinh Doanh' in content:
                    matches.append(f"Dữ Liệu Lớn Trong Kinh Doanh ({content.count('Dữ Liệu Lớn Trong Kinh Doanh')})")
                if matches:
                    rel_path = os.path.relpath(path, root_dir)
                    print(f"{rel_path}: {', '.join(matches)}")
            except Exception as e:
                pass
