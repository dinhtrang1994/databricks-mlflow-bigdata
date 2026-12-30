import re

with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    py_text = f.read()

with open('scratch/docx_tables_figs.txt', 'w', encoding='utf-8') as out:
    for m in re.finditer(r'(Bảng \d+\.\d+|Hình \d+\.\d+)[^\n"\']+', py_text):
        out.write(f'{m.group(0)}\n')

print("Extracted successfully.")
