import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(r'04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if line.strip().startswith('|') and not lines[i-1].strip().startswith('|'):
        caption = lines[i-1].strip()
        print(f"Table starting at line {i+1}:")
        print(f"  Preceding line: {repr(caption)}")
