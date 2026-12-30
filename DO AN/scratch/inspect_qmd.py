import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    text = f.read()

print('=== TỔNG QUAN FILE 04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd ===')
print('Số dòng:', len(text.splitlines()))

# Tìm các tiêu đề heading # và ##
headings = re.findall(r'^(#{1,3}\s+.*)', text, re.MULTILINE)
print('\nDanh sách headings:')
for h in headings:
    print(' ', h)

# Tìm các code chunk
chunks = re.findall(r'```\{(python|sql|r)\}(.*?)```', text, re.DOTALL)
print(f'\nSố code chunks tìm thấy: {len(chunks)}')
for i, (lang, code) in enumerate(chunks):
    first_line = [l.strip() for l in code.strip().splitlines() if l.strip()][:1]
    print(f' Chunk {i+1} [{lang}]: {first_line}')

