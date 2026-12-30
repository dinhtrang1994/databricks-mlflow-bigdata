import re

with open('04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    text = f.read()

figs = re.findall(r'!\[([^\]]+)\]\(([^\)]+)\)', text)
with open('scratch/qmd_figs_list.txt', 'w', encoding='utf-8') as out:
    for caption, path in figs:
        out.write(f"{caption} -> {path}\n")

print(f"Found {len(figs)} figures in QMD.")
