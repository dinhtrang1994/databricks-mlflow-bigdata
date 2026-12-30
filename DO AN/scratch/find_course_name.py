import glob, re

patterns = [
    '03_Bao_Cao_Tieu_Luan/*.md',
    '03_Bao_Cao_Tieu_Luan/*.py',
    '04_Tai_Lieu_QMD/*.qmd',
    '02_Code_Databricks/*.py',
    'AGENTS.md',
    'README.md'
]

matches = []
for p in patterns:
    for fpath in glob.glob(p):
        with open(fpath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        for idx, line in enumerate(lines):
            if re.search(r'Dữ Liệu Lớn Trong Kinh Doanh|Big Data Analytics in Business', line, re.I):
                matches.append((fpath, idx + 1, line.strip()))

with open('scratch/course_name_matches.txt', 'w', encoding='utf-8') as out:
    for fpath, lnum, line in matches:
        out.write(f"{fpath}:{lnum}: {line}\n")

print(f"Total occurrences found: {len(matches)}")
