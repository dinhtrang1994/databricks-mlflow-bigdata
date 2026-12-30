import sys, docx
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')
for i, t in enumerate(doc.tables[:2]):
    print(f'=== TABLE {i} ({len(t.rows)} rows, {len(t.columns)} cols) ===')
    for r in t.rows:
        print('   ', ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells))

