import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(r'04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if any(k in line for k in ['trễ hẹn', 'Bảng 4.5', 'Dữ Liệu Lớn Trong Kinh Doanh', 'Học phần:']):
            print(f"Line {i}: {line.strip()}")
