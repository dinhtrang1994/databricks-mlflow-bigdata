import os, sys, json, re
import docx

sys.stdout.reconfigure(encoding='utf-8')

uploaded_nb_path = r'C:/Users/admin/.gemini/antigravity/brain/82eb8530-efff-40b6-9d27-538da386a723/.user_uploaded/media_1793714444052_7210a62c.ipynb'
docx_path = r'D:\Ai\BD2\DO AN\DinhNguyenHuyenTrang\Bao_Cao_BigData_DinhNguyenHuyenTrang.docx'
local_nb_path = r'D:\Ai\BD2\DO AN\DinhNguyenHuyenTrang\Databricks_Notebook_DinhNguyenHuyenTrang.ipynb'

print("=== 1. KIỂM TRA FILE ĐƯỢC UPLOAD ===")
print("Uploaded file exists:", os.path.exists(uploaded_nb_path))
if os.path.exists(uploaded_nb_path):
    print("Size:", os.path.getsize(uploaded_nb_path), "bytes")
    with open(uploaded_nb_path, 'r', encoding='utf-8', errors='ignore') as f:
        uploaded_nb = json.load(f)
    print("Uploaded NB total cells:", len(uploaded_nb.get('cells', [])))

print("\n=== 2. KIỂM TRA LOCAL NOTEBOOK ===")
print("Local NB exists:", os.path.exists(local_nb_path))
if os.path.exists(local_nb_path):
    print("Size:", os.path.getsize(local_nb_path), "bytes")
    with open(local_nb_path, 'r', encoding='utf-8', errors='ignore') as f:
        local_nb = json.load(f)
    print("Local NB total cells:", len(local_nb.get('cells', [])))

# So sánh 2 file notebook trước
if os.path.exists(uploaded_nb_path) and os.path.exists(local_nb_path):
    with open(uploaded_nb_path, 'r', encoding='utf-8', errors='ignore') as f1, open(local_nb_path, 'r', encoding='utf-8', errors='ignore') as f2:
        c1 = f1.read()
        c2 = f2.read()
    print("Uploaded NB == Local NB:", c1 == c2)

# Đọc nội dung docx
doc = docx.Document(docx_path)
print("\nDocx paragraphs:", len(doc.paragraphs), "tables:", len(doc.tables))

