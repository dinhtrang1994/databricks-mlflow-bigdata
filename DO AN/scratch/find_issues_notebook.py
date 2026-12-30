import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(r'02_Code_Databricks/create_notebook_databricks.py', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if any(k in line for k in ['trễ hẹn', 'Dữ Liệu Lớn Trong Kinh Doanh', 'BigData Analytics in Business']):
            print(f"Line {i}: {line.strip()}")
