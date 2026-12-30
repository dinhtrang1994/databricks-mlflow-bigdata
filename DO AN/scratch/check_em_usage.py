import sys, re, docx
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')
for i, p in enumerate(doc.paragraphs):
    if re.search(r'\bem\b', p.text, re.IGNORECASE):
        print(f'P{i+1}: {p.text}')
