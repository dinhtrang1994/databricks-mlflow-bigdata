import sys, docx
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')

print('=== KIỂM TRA FILE WORD BAO_CAO_BIGDATA_DINHNGUYENHUYENTRANG.DOCX ===')
print('Số đoạn văn (paragraphs):', len(doc.paragraphs))
print('Số bảng (tables):', len(doc.tables))
print('Số phần (sections):', len(doc.sections))

# In 10 đoạn đầu tiên
print('\n--- 10 ĐOẠN ĐẦU TIÊN (TRANG BÌA & MỞ ĐẦU) ---')
for i, p in enumerate(doc.paragraphs[:10]):
    if p.text.strip():
        print(f'{i+1}. {p.text.strip()[:100]}')

# Kiểm tra bảng bìa
print('\n--- BẢNG THÔNG TIN TRANG BÌA ---')
if doc.tables:
    t0 = doc.tables[0]
    for r in t0.rows:
        print(' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells))

