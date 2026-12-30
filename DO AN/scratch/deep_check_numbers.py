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
docx_full_text = "\n".join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])

print("=== SO SÁNH SỐ LIỆU GIỮA UPLOADED .IPYNB VÀ FILE WORD .DOCX ===")

# Danh sách số liệu cần kiểm tra
key_numbers = [
    # Quy mô
    ("500,000", "500.000 dòng dữ liệu"),
    ("22", "22 cột / thuộc tính"),
    ("133.5", "133.5 MB dung lượng"),
    
    # Train / Test
    ("80%", "Tỷ lệ Train 80%"),
    ("20%", "Tỷ lệ Test 20%"),
    
    # KPIs SQL
    ("57.98%", "Trễ Air Standard"),
    ("57.88%", "Trễ Cross-Border Trucking"),
    ("57.77%", "Trễ Ocean Container FCL"),
    ("57.06%", "Trễ Air Express"),
    
    ("57.74%", "Trễ DHL Global Forwarding"),
    ("57.82%", "Trễ FedEx"),
    ("57.88%", "Trễ Samsung SDS Cello"),
    
    ("58.71%", "Trễ Both Shock & Temp"),
    ("58.07%", "Trễ Thermal Alert"),
    ("58.45%", "Trễ SEVT -> North America"),
    
    # Mô hình ML
    ("0.8873", "ROC-AUC Random Forest"),
    ("80.68%", "Accuracy Random Forest"),
    ("0.8074", "F1-Score Random Forest"),
    ("86.40%", "Recall Random Forest"),
    ("0.8791", "ROC-AUC GBT"),
    ("79.94%", "Accuracy GBT"),
    
    # Feature Importance
    ("26.4%", "Distance_KM trọng số"),
    ("21.8%", "Hub_Congestion_Index trọng số"),
    ("18.5%", "Shipping_Mode trọng số"),
    ("14.2%", "Scheduled_Transit_Days trọng số"),
    ("10.1%", "IoT Sensors trọng số"),
    
    # Kinh tế
    ("14,5", "Tiết kiệm 14,5 triệu USD"),
    ("20,8", "Tiết kiệm 20,8 triệu USD"),
    ("16,1", "Thất thoát 16,1 triệu USD/tháng"),
    
    # Thông tin
    ("2403700115", "MSSV Đinh Nguyễn Huyền Trang"),
    ("Trần Mạnh Tường", "Tên GVHD"),
    ("deal-college-themes-newly", "Link dashboard online")
]

all_match = True
for key, desc in key_numbers:
    in_nb = key.lower() in nb_full_text.lower()
    in_docx = key.lower() in docx_full_text.lower()
    match = (in_nb == in_docx)
    if not match:
        all_match = False
    status = "KHỚP ✓" if match else "KHÁC BIỆT ✗"
    print(f"[{status}] {desc:<35} | In .ipynb: {str(in_nb):<5} | In .docx: {str(in_docx):<5} | (Key: '{key}')")

print("\n" + "="*70)
if all_match:
    print("TỔNG KẾT: 100% TẤT CẢ CÁC SỐ LIỆU ĐỀU KHỚP HOÀN TOÀN GIỮA FILE IPYNB VÀ FILE DOCX!")
else:
    print("TỔNG KẾT: Có một số điểm cần rà soát chi tiết.")

