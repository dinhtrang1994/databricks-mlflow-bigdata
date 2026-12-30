import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(r'03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if line.strip().startswith('|') and not lines[i-1].strip().startswith('|'):
        # start of a table
        caption = lines[i-1].strip()
        print(f"Table starting at line {i+1}:")
        print(f"  Preceding line: {repr(caption)}")
