import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print('Tổng số dòng:', len(lines))
# In cấu trúc đề mục
for i, l in enumerate(lines):
    if l.startswith('#'):
        print(f'{i+1}: {l.strip()}')

