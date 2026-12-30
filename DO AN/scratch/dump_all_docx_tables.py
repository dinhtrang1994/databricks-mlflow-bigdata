import docx, sys, json
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r'D:\Ai\BD2\DO AN\DinhNguyenHuyenTrang\Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')

tables_data = []
for i, t in enumerate(doc.tables):
    t_info = {
        "index": i + 1,
        "rows": len(t.rows),
        "cols": len(t.columns),
        "data": []
    }
    for r in t.rows:
        row_cells = [c.text.strip().replace('\n', ' ') for c in r.cells]
        t_info["data"].append(row_cells)
    tables_data.append(t_info)

with open('scratch/docx_tables_dump.json', 'w', encoding='utf-8') as f:
    json.dump(tables_data, f, ensure_ascii=False, indent=2)

print(f"Đã dump {len(tables_data)} bảng vào scratch/docx_tables_dump.json")

