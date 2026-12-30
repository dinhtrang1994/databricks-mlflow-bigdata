import glob
import os

base = r'd:\Ai\BD2\baigiai\extracted_zips'
out_dir = r'd:\Ai\BD2\baigiai\all_exercises_txt'
os.makedirs(out_dir, exist_ok=True)

for ex_path in sorted(glob.glob(base + '/**/exercise-session-*.md', recursive=True)):
    fn = os.path.basename(ex_path)
    with open(ex_path, 'r', encoding='utf-8') as f:
        content = f.read()
    with open(os.path.join(out_dir, fn.replace('.md', '.txt')), 'w', encoding='utf-8') as f:
        f.write(content)

print("Saved all exercise files to txt.")
