import docx, sys
sys.stdout.reconfigure(encoding='utf-8')

doc = docx.Document(r'D:\Ai\BD2\DO AN\DinhNguyenHuyenTrang\Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')

for p in doc.paragraphs:
    if 'triệu USD' in p.text:
        print("P:", p.text.strip())

