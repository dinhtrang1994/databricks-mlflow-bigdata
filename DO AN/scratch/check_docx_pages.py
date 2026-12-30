with open('03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# Tìm tất cả comment TRANG xx
pages = re.findall(r'# TRANG (\d+): ([^\n]+)', text)
with open('scratch/docx_pages_map.txt', 'w', encoding='utf-8') as out:
    for page_num, desc in pages:
        out.write(f"Trang {page_num}: {desc}\n")

print(f"Total pages mapped: {len(pages)}")
