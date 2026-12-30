import sys, docx, json
sys.stdout.reconfigure(encoding='utf-8')

# Đọc docx
doc = docx.Document('03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx')
print('=== DOCX PARAGRAPHS & TABLES ===')
print(f'Tổng số đoạn văn: {len(doc.paragraphs)}, Tổng số bảng: {len(doc.tables)}')

# Đọc Notebook để lấy chính xác code và kết quả
with open('02_Code_Databricks/Do_An_BigData_Late_Delivery_Databricks.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)
print(f'Tổng số cell notebook: {len(nb["cells"])}')

for i, c in enumerate(nb['cells']):
    ctype = c.get('cell_type')
    src = ''.join(c.get('source', []))
    lines = [l.strip() for l in src.splitlines() if l.strip()]
    first = lines[0] if lines else '(empty)'
    print(f'Cell {i+1} [{ctype}]: {first[:80]}')

