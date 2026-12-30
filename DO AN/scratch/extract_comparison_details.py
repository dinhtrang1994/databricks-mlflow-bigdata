import json, re, sys
import docx

sys.stdout.reconfigure(encoding='utf-8')

uploaded_nb_path = r'C:/Users/admin/.gemini/antigravity/brain/82eb8530-efff-40b6-9d27-538da386a723/.user_uploaded/media_1793714444052_7210a62c.ipynb'
docx_path = r'D:\Ai\BD2\DO AN\DinhNguyenHuyenTrang\Bao_Cao_BigData_DinhNguyenHuyenTrang.docx'

with open(uploaded_nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

nb_full_text = ""
for cell in nb.get('cells', []):
    nb_full_text += "".join(cell.get('source', [])) + "\n\n"

doc = docx.Document(docx_path)

print("=== SO SÁNH ĐỐI CHIẾU CHI TIẾT TỪNG PHẦN ===")

# 1. Bảng Shipping Mode
print("\n1. BẢNG TỶ LỆ TRỄ THEO PHƯƠNG THỨC VẬN CHUYỂN (SHIPPING MODE):")
print("Trong file Uploaded (.ipynb):")
for line in nb_full_text.splitlines():
    if any(m in line for m in ['Air Standard', 'Ocean Container', 'Cross-Border', 'Air Express']) and '%' in line:
        print("  ", line.strip())

print("\nTrong file Word (.docx):")
t7 = doc.tables[6] # Bảng 7
for r in t7.rows:
    print("  ", ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells))

# 2. Bảng 3PL
print("\n2. BẢNG ĐÁNH GIÁ HÃNG VẬN TẢI 3PL:")
print("Trong file Uploaded (.ipynb):")
for line in nb_full_text.splitlines():
    if any(m in line for m in ['DHL', 'Samsung SDS Cello', 'UPS', 'FedEx', 'CJ Logistics']) and '%' in line:
        print("  ", line.strip())

print("\nTrong file Word (.docx):")
t8 = doc.tables[7] # Bảng 8
for r in t8.rows:
    print("  ", ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells))

# 3. Bảng IoT
print("\n3. BẢNG CẢNH BÁO CẢM BIẾN IOT:")
print("Trong file Uploaded (.ipynb):")
for line in nb_full_text.splitlines():
    if any(m in line for m in ['Both Shock', 'Shock Alert', 'Thermal Alert', 'Normal Sensor']) and '%' in line:
        print("  ", line.strip())

print("\nTrong file Word (.docx):")
t9 = doc.tables[8] # Bảng 9
for r in t9.rows:
    print("  ", ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells))

# 4. Feature Importance
print("\n4. BẢNG TẦM QUAN TRỌNG ĐẶC TRƯNG (FEATURE IMPORTANCE):")
print("Trong file Uploaded (.ipynb):")
for line in nb_full_text.splitlines():
    if any(m in line for m in ['Distance_KM', 'Hub_Congestion_Index', 'Shipping_Mode', 'Scheduled_Transit_Days', 'IoT_Shock']) and '%' in line:
        print("  ", line.strip())

print("\nTrong file Word (.docx):")
t13 = doc.tables[12] # Bảng 13
for r in t13.rows:
    print("  ", ' | '.join(c.text.strip().replace('\n', ' ') for c in r.cells))

# 5. Tác động tài chính
print("\n5. TÁC ĐỘNG TÀI CHÍNH:")
print("Trong file Uploaded (.ipynb):")
for line in nb_full_text.splitlines():
    if any(m in line for m in ['triệu USD', 'thất thoát', 'tiết kiệm']) and ('14,' in line or '16,' in line or '20,' in line):
        print("  ", line.strip())

print("\nTrong file Word (.docx):")
for p in doc.paragraphs:
    if any(m in p.text for m in ['triệu USD', 'SLA']) and ('21,' in p.text or '30,' in p.text or '14,' in p.text):
        print("  ", p.text.strip()[:150])

