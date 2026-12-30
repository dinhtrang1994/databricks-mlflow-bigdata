import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    qmd = f.read()

# Kiểm tra xem có bảng kết quả bên dưới code không
# Trong qmd, sau code chunk sql hoặc python, có bảng kết quả Markdown hiển thị không?
print('Có bảng kết quả trong QMD:')
tables = re.findall(r'(\|[^\n]+\|\n\|(?:\s*[:-]+[-| :]*)\|\n(?:\|[^\n]+\|\n)+)', qmd)
print(f'Tìm thấy {len(tables)} bảng dữ liệu trong QMD')
for i, t in enumerate(tables[:5]):
    print(f'Bảng {i+1}:')
    print(t[:200])
    print('...')

