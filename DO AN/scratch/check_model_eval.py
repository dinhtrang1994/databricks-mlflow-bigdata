import sys, json, docx
sys.stdout.reconfigure(encoding='utf-8')

# Đọc Notebook
with open('DinhNguyenHuyenTrang/Databricks_Notebook_DinhNguyenHuyenTrang.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

print('--- NOTEBOOK CELLS VỀ ĐÁNH GIÁ MÔ HÌNH ---')
for i, cell in enumerate(nb['cells']):
    src = ''.join(cell.get('source', []))
    ctype = cell.get('cell_type')
    if any(k in src for k in ['Evaluator', 'evaluator', 'ROC', 'Accuracy', 'accuracy', 'F1', 'f1', 'AUC', 'auc']):
        print(f'Cell {i} ({ctype}):')
        print(src[:400])
        print('...')

print('\n--- ĐOẠN ĐÁNH GIÁ MÔ HÌNH TRONG BÁO CÁO DOCX ---')
doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')
for p in doc.paragraphs:
    if any(k in p.text for k in ['ROC', 'AUC', 'F1', 'Accuracy', 'Độ chính xác']):
        print('P:', p.text[:200])

for t in doc.tables:
    for row in t.rows:
        row_txt = ' | '.join(c.text.strip().replace('\n', ' ') for c in row.cells)
        if any(k in row_txt for k in ['ROC', 'AUC', 'F1', 'Accuracy', 'Độ chính xác', 'Random Forest', 'GBT']):
            print('Table Row:', row_txt[:200])
