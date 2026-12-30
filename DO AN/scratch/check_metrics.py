import sys, re, json
import docx

sys.stdout.reconfigure(encoding='utf-8')

print('=== 4. KIỂM TRA SỐ LIỆU CHỈ SỐ MÔ HÌNH VÀ THỐNG KÊ ===')

# Trong Notebook
with open('DinhNguyenHuyenTrang/Databricks_Notebook_DinhNguyenHuyenTrang.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

nb_text = ''
for cell in nb['cells']:
    nb_text += ''.join(cell.get('source', [])) + '\n'

# Trong Báo cáo Word
doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')
doc_text = '\n'.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])

# Trong Dashboard app.py & app.js
with open('DinhNguyenHuyenTrang/Dashboard_DinhNguyenHuyenTrang/app.js', 'r', encoding='utf-8') as f:
    dash_js = f.read()

metrics = ['500,000', '500.000', '57.80', '57.8%', '41.6', '80.68', '0.8873', '0.8074', '400,445', '99,555', 'RandomForest', 'GBT', 'Logistic']

print('--- TÌM KIẾM CÁC CHỈ SỐ QUAN TRỌNG TRONG CÁC TỆP ---')
for m in metrics:
    in_nb = m.lower() in nb_text.lower()
    in_doc = m.lower() in doc_text.lower()
    in_js = m.lower() in dash_js.lower()
    print(f'{m:<15} | Notebook: {str(in_nb):<5} | Docx: {str(in_doc):<5} | Dashboard JS: {str(in_js):<5}')

