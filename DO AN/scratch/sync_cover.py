import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

md_path = r"d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md"
qmd_path = r"d:\Ai\BD2\DO AN\04_Tai_Lieu_QMD\Do_An_BigData_Late_Delivery.qmd"

# 1. Update MD file
with open(md_path, "r", encoding="utf-8") as f:
    md_content = f.read()

md_content_fixed = md_content.replace("*   **Tên học phần:** Dữ Liệu Lớn (BigData)\n", "")
md_content_fixed = md_content_fixed.replace("*   **Tên học phần:** Dữ Liệu Lớn (BigData)\r\n", "")

if md_content != md_content_fixed:
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content_fixed)
    print("Successfully removed from MD.")
else:
    print("Already removed or not found in MD.")

# 2. Update QMD file
with open(qmd_path, "r", encoding="utf-8") as f:
    qmd_content = f.read()

qmd_content_fixed = qmd_content.replace("*   **Tên học phần:** Dữ Liệu Lớn (BigData)\n", "")
qmd_content_fixed = qmd_content_fixed.replace("*   **Tên học phần:** Dữ Liệu Lớn (BigData)\r\n", "")

if qmd_content != qmd_content_fixed:
    with open(qmd_path, "w", encoding="utf-8") as f:
        f.write(qmd_content_fixed)
    print("Successfully removed from QMD.")
else:
    print("Already removed or not found in QMD.")
