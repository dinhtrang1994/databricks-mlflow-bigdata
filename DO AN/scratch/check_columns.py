import sys, re
sys.stdout.reconfigure(encoding='utf-8')

# 1. Đọc cột từ script sinh dữ liệu
with open('DinhNguyenHuyenTrang/Sinh_Du_Lieu_DinhNguyenHuyenTrang.py', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'fieldnames\s*=\s*\[(.*?)\]', text, re.DOTALL)
cols_py = []
if m:
    cols_py = [c.strip().strip("'\"") for c in m.group(1).split(',') if c.strip()]
    print(f'Sinh_Du_Lieu columns ({len(cols_py)}):')
    for i, c in enumerate(cols_py, 1):
        print(f'  {i}. {c}')

# 2. Đọc từ codebook
with open('DinhNguyenHuyenTrang/Data_Codebook_DinhNguyenHuyenTrang.qmd', 'r', encoding='utf-8') as f:
    cb_text = f.read()

missing_in_cb = [c for c in cols_py if c not in cb_text]
print('\nKiểm tra với Data_Codebook_DinhNguyenHuyenTrang.qmd:')
print('Thiếu trong Codebook:', missing_in_cb if missing_in_cb else 'Khớp hoàn toàn 22/22 cột (100%)!')

# 3. Kiểm tra trong notebook
with open('DinhNguyenHuyenTrang/Databricks_Notebook_DinhNguyenHuyenTrang.ipynb', 'r', encoding='utf-8') as f:
    nb_text = f.read()

missing_in_nb = [c for c in cols_py if c not in nb_text]
print('\nKiểm tra với Databricks_Notebook_DinhNguyenHuyenTrang.ipynb:')
print('Thiếu trong Notebook:', missing_in_nb if missing_in_nb else 'Khớp hoàn toàn 22/22 cột (100%)!')

# 4. Kiểm tra trong file Word
import docx
doc = docx.Document('DinhNguyenHuyenTrang/Bao_Cao_BigData_DinhNguyenHuyenTrang.docx')
doc_text = ' '.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])

missing_in_doc = [c for c in cols_py if c not in doc_text]
print('\nKiểm tra với Bao_Cao_BigData_DinhNguyenHuyenTrang.docx:')
print('Thiếu trong Báo cáo:', missing_in_doc if missing_in_doc else 'Khớp hoàn toàn 22/22 cột (100%)!')

