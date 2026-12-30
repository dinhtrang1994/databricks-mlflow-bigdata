import os, shutil, sys
sys.stdout.reconfigure(encoding='utf-8')

target_folder = 'DinhNguyenHuyenTrang'
dash_dir = os.path.join(target_folder, 'Dashboard_DinhNguyenHuyenTrang')

# 1. Xóa thư mục Dashboard_DinhNguyenHuyenTrang
if os.path.exists(dash_dir):
    shutil.rmtree(dash_dir)
    print('1. Đã xóa thành công thư mục Dashboard_DinhNguyenHuyenTrang!')
else:
    print('1. Thư mục Dashboard_DinhNguyenHuyenTrang đã được xóa trước đó.')

# 2. Cập nhật file Danh_Sach_Nop_Bai_DinhNguyenHuyenTrang.txt
txt_path = os.path.join(target_folder, 'Danh_Sach_Nop_Bai_DinhNguyenHuyenTrang.txt')
new_content = '''========================================================================================
HỒ SƠ CÁC FILE NỘP ĐỒ ÁN BIG DATA
CHƯƠNG TRÌNH SAMSUNG INNOVATION CAMPUS (SIC)
========================================================================================

ĐỀ TÀI: DỰ ĐOÁN RỦI RO GIAO HÀNG TRỄ (LATE DELIVERY RISK PREDICTION) TRONG CHUỖI CUNG ỨNG
        THIẾT BỊ ĐIỆN TỬ TOÀN CẦU CỦA SAMSUNG ELECTRONICS

• Giảng viên hướng dẫn:  Thầy Trần Mạnh Tường
• Sinh viên thực hiện:   Đinh Nguyễn Huyền Trang
• Mã số sinh viên:       2403700115
• Khóa học:              Dữ Liệu Lớn (BigData) - SIC UFM_BD2
• Trường:                Trường Đại học Quản lý và Công nghệ TPHCM
• Nền tảng thực thi:     Databricks Lakehouse Platform (Databricks Community Edition)
• Quy mô dữ liệu:        500.000 bản ghi Delta Lake (133.5 MB, 22 thuộc tính)

----------------------------------------------------------------------------------------
DANH MỤC CÁC TỆP TIN:
----------------------------------------------------------------------------------------

1. Bao_Cao_BigData_DinhNguyenHuyenTrang.docx:
   - Toàn văn Báo cáo tiểu luận hoàn chỉnh (5 chương, chuẩn APA 7th, dưới 40 trang).
   - Cơ sở lý thuyết, kiến trúc Medallion Lakehouse,
     phân tích Spark SQL, huấn luyện Spark MLlib (GBT Classifier) và đề xuất quản trị SCM.

2. Databricks_Notebook_DinhNguyenHuyenTrang.ipynb:
   - File Databricks Notebook hoàn chỉnh gồm 5 bước (Bronze -> Silver -> Spark SQL KPIs ->
     Spark MLlib Pipeline -> Gold Delta Table & Business Insights).
   - Nạp trực tiếp vào Databricks Community Edition qua tính năng Workspace -> Import.

3. Link_Dashboard_DinhNguyenHuyenTrang.txt:
   - Chứa đường link truy cập trực tuyến HTTPS.

4. Mo_Dashboard_DinhNguyenHuyenTrang.html:
   - Tệp Dashboard vận hành SCM độc lập nguyên khối (1-Click Standalone HTML).
   - Thầy chỉ cần nhấp đúp là mở ra giao diện đầy đủ 100% màu sắc, thẻ KPI, biểu đồ phân tích
     và mô phỏng dự báo AI trên trình duyệt mà không cần cài đặt phần mềm hay kết nối mạng.

5. Data_Codebook_DinhNguyenHuyenTrang.qmd:
   - Phụ lục Từ điển dữ liệu (Data Codebook) giải thích chi tiết ý nghĩa 22 thuộc tính.

6. Sinh_Du_Lieu_DinhNguyenHuyenTrang.py:
   - Kịch bản Python tự động sinh tập dữ liệu lớn 500.000 dòng.

========================================================================================
Em xin kính chúc Thầy Trần Mạnh Tường luôn dồi dào sức khỏe và gặt hái nhiều thành công!
'''

with open(txt_path, 'w', encoding='utf-8') as f:
    f.write(new_content)
print('2. Đã cập nhật Danh_Sach_Nop_Bai_DinhNguyenHuyenTrang.txt!')

print('\nDanh sách tệp tin hiện tại trong DinhNguyenHuyenTrang/:')
for f in os.listdir(target_folder):
    fp = os.path.join(target_folder, f)
    print(f' - {f} ({os.path.getsize(fp):,} bytes)')

