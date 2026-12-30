import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/docx_tables_dump.json', 'r', encoding='utf-8') as f:
    tables = json.load(f)

for t in tables[4:]: # Từ bảng 5 trở đi
    print(f"\n==================== BẢNG {t['index']} ({t['rows']} dòng x {t['cols']} cột) ====================")
    for r in t['data']:
        print(" | ".join(r))

