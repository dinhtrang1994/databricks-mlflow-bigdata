import docx, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r'D:\Ai\BD2\DO AN\DinhNguyenHuyenTrang\Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')

print(f"Tổng số bảng trong Docx: {len(doc.tables)}")
for i, t in enumerate(doc.tables):
    rows = len(t.rows)
    cols = len(t.columns)
    header = ' | '.join(c.text.strip().replace('\n', ' ') for c in t.rows[0].cells[:4])
    print(f"\n--- BẢNG {i+1} ({rows} rows x {cols} cols): {header[:100]} ---")
    for r in t.rows[1:min(5, rows)]:
        row_txt = ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells[:4])
        print("  ", row_txt[:100])

