import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    text = f.read()

chunks = re.findall(r'```\{(python|sql|r)\}(.*?)```', text, re.DOTALL)
print(f'Tổng số {len(chunks)} code chunks trong Do_An_BigData_Late_Delivery.qmd:\n')
for i, (lang, code) in enumerate(chunks):
    print(f'=== CHUNK {i+1} [{lang}] ===')
    lines = code.strip().splitlines()
    for l in lines[:10]:
        print(' ', l)
    if len(lines) > 10:
        print(f'  ... ({len(lines)-10} dòng nữa)')
    print()

