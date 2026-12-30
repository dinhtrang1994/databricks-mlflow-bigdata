import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

files_to_check = [
    '03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md',
    '04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd',
    '03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py',
    '02_Code_Databricks/create_notebook_databricks.py'
]

for filepath in files_to_check:
    print(f"\n=================== {filepath} ===================")
    if not os.path.exists(filepath):
        print("File NOT FOUND!")
        continue
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"Total chars: {len(content)}")
    print(f"Count 'trễ hẹn': {content.count('trễ hẹn')}")
    print(f"Count 'Bảng 4.5': {content.count('Bảng 4.5')}")
    print(f"Count 'Bảng 4.3': {content.count('Bảng 4.3')}")
    print(f"Count 'Dữ Liệu Lớn (BigData)': {content.count('Dữ Liệu Lớn (BigData)')}")
    print(f"Count 'Dữ Liệu Lớn Trong Kinh Doanh': {content.count('Dữ Liệu Lớn Trong Kinh Doanh')}")
    print(f"Count 'Trí tuệ nhân tạo': {content.count('Trí tuệ nhân tạo')}")
    print(f"Count 'môn học BigData': {content.count('môn học BigData')}")
