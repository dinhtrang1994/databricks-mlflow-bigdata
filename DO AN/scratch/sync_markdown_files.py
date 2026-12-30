# -*- coding: utf-8 -*-
"""
Script đồng bộ BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md và Do_An_BigData_Late_Delivery.qmd
"""

import re

# 1. CẬP NHẬT BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md
md_path = '03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md'
with open(md_path, 'r', encoding='utf-8') as f:
    md_text = f.read()

# Bỏ dòng mã số đề tài
md_text = re.sub(r'\*\s+\*\*Mã số đề tài:\*\*.*?\n', '', md_text)

# Bỏ các () về số điểm
md_text = re.sub(r'\s*\(\d+%\s*ĐIỂM\)', '', md_text, flags=re.IGNORECASE)

# Thay thế TOC với link markdown có thể nhấn vào được
old_toc_pattern = r'## MỤC LỤC BÁO CÁO TIỂU LUẬN\n\n[\s\S]*?(?=---\n\n## DANH MỤC BẢNG BIỂU)'

new_toc = '''## MỤC LỤC BÁO CÁO TIỂU LUẬN

* [**LỜI MỞ ĐẦU & TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM HỌC THUẬT**](#lời-mở-đầu--tuyên-bố-miễn-trừ-trách-nhiệm-học-thuật) (Trang 1)
* [**LỜI CẢM ƠN**](#lời-cảm-ơn) (Trang 2)
* [**THÔNG TIN CHUNG VỀ ĐỀ TÀI & PHÂN CÔNG NHIỆM VỤ**](#thông-tin-chung-về-đề-tài--phân-công-nhiệm-vụ) (Trang 3)
* [**MỤC LỤC BÁO CÁO TIỂU LUẬN**](#mục-lục-báo-cáo-tiểu-luận) (Trang 4)
* [**DANH MỤC BẢNG BIỂU & HÌNH ẢNH**](#danh-mục-bảng-biểu-list-of-tables) (Trang 5)
* [**CHƯƠNG 1: TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH**](#chương-1-tính-cấp-thiết-của-đề-tài--bài-toán-kinh-doanh) (Trang 6)
  * [1.1. Bối cảnh chuỗi cung ứng thiết bị điện tử toàn cầu của Samsung Electronics](#11-bối-cảnh-chuỗi-cung-ứng-thiết-bị-điện-tử-toàn-cầu-của-samsung-electronics) (Trang 6)
  * [1.2. Nỗi đau nghiệp vụ (Pain Points) & Mục tiêu giải pháp Dữ Liệu Lớn](#12-nỗi-đau-nghiệp-vụ-pain-points--mục-tiêu-giải-pháp-dữ-liệu-lớn) (Trang 7)
  * [1.3. Ghi chú về nguồn gốc và tính chất của bộ dữ liệu (Data Source Note)](#13-ghi-chú-về-nguồn-gốc-và-tính-chất-của-bộ-dữ-liệu-data-source-note) (Trang 8)
  * [1.4. Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)](#14-phân-tích-đặc-tính-dữ-liệu-lớn-theo-mô-hình-5vs-big-data-5vs-framework) (Trang 8)
  * [1.5. Mô tả tập dữ liệu và từ điển biến cốt lõi (Data Dictionary)](#15-mô-tả-tập-dữ-liệu-và-từ-điển-biến-cốt-lõi-data-dictionary) (Trang 9)
* [**CHƯƠNG 2: KIẾN TRÚC MEDALLION LAKEHOUSE & BRONZE LAYER**](#chương-2-kiến-trúc-medallion-lakehouse--bronze-layer) (Trang 10)
  * [2.1. Tổng quan Kiến trúc Medallion Lakehouse 3 tầng](#21-tổng-quan-kiến-trúc-medallion-lakehouse-3-tầng) (Trang 10)
  * [2.2. Nạp dữ liệu vào DBFS và khởi tạo Bronze Delta Table](#22-nạp-dữ-liệu-vào-dbfs-và-khởi-tạo-bronze-delta-table) (Trang 10)
* [**CHƯƠNG 3: LÀM SẠCH SILVER & PHÂN TÍCH SPARK SQL**](#chương-3-làm-sạch-silver--phân-tích-spark-sql) (Trang 11)
  * [3.1. Tiền xử lý dữ liệu & Phòng ngừa rò rỉ dữ liệu (Data Leakage Prevention)](#31-tiền-xử-lý-dữ-liệu--phòng-ngừa-rò-rỉ-dữ-liệu-data-leakage-prevention) (Trang 11)
  * [3.2. Phân tích khám phá và tính toán chỉ số kinh doanh bằng Spark SQL](#32-phân-tích-khám-phá-và-tính-toán-chỉ-số-kinh-doanh-bằng-spark-sql) (Trang 11)
* [**CHƯƠNG 4: XÂY DỰNG MÔ HÌNH HỌC MÁY SPARK MLLIB & GOLD LAYER**](#chương-4-xây-dựng-mô-hình-học-máy-spark-mllib--gold-layer) (Trang 14)
  * [4.1. Thiết kế Spark MLlib Pipeline phân tán](#41-thiết-kế-spark-mllib-pipeline-phân-tán) (Trang 14)
  * [4.2. Huấn luyện và Đánh giá Mô hình Thực nghiệm trên Databricks](#42-huấn-luyện-và-đánh-giá-mô-hình-thực-nghiệm-trên-databricks) (Trang 14)
  * [4.3. Bảng Gold và Cảnh báo Lô hàng Giá trị cao bị Nguy cơ Trễ hạn](#43-bảng-gold-và-cảnh-báo-lô-hàng-giá-trị-cao-bị-nguy-cơ-trễ-hạn) (Trang 15)
  * [4.4. Thử nghiệm Dự báo Thời gian thực cho Lô hàng Mới Xuất xưởng](#44-thử-nghiệm-dự-báo-thời-gian-thực-cho-lô-hàng-mới-xuất-xưởng) (Trang 15)
  * [4.5. Phân tích Tầm quan trọng của các Đặc trưng (Feature Importances)](#45-phân-tích-tầm-quan-trọng-của-các-đặc-trưng-feature-importances) (Trang 16)
  * [4.6. Triển khai Hệ thống Dashboard Điều hành Chuỗi Cung ứng (SCM Control Tower)](#46-triển-khai-hệ-thống-dashboard-điều-hành-chuỗi-cung-ứng-scm-control-tower) (Trang 17)
* [**CHƯƠNG 5: Ý NGHĨA KINH DOANH & KHUYẾN NGHỊ QUẢN TRỊ**](#chương-5-ý-nghĩa-kinh-doanh--khuyến-nghị-quản-trị) (Trang 19)
  * [5.1. Đánh giá tác động tài chính và hiệu quả vận hành chuỗi cung ứng](#51-đánh-giá-tác-động-tài-chính-và-hiệu-quả-vận-hành-chuỗi-cung-ứng) (Trang 19)
  * [5.2. Ba chiến lược hành động đề xuất cho Ban Giám đốc Chuỗi cung ứng](#52-ba-chiến-lược-hành-động-đề-xuất-cho-ban-giám-đốc-chuỗi-cung-ứng) (Trang 19)
  * [5.3. Những hạn chế còn tồn tại và bài học kinh nghiệm thu nhận](#53-những-hạn-chế-còn-tồn-tại-và-bài-học-kinh-nghiệm-thu-nhận) (Trang 20)
* [**TÀI LIỆU THAM KHẢO & PHỤ LỤC DỰ ÁN**](#tài-liệu-tham-khảo--phụ-lục-dự-án) (Trang 20)

'''

md_text = re.sub(old_toc_pattern, new_toc, md_text)

# Cập nhật Danh mục Bảng biểu & Hình ảnh có link
old_tables_pattern = r'## DANH MỤC BẢNG BIỂU \(LIST OF TABLES\)[\s\S]*?(?=---\n\n## DANH MỤC HÌNH ẢNH)'
new_tables = '''## DANH MỤC BẢNG BIỂU (LIST OF TABLES)

* [**Bảng 1.1:** Bảng phân công nhiệm vụ và mức độ hoàn thành](#bảng-phân-công-nhiệm-vụ-và-mức-độ-hoàn-thành-mục-21) (Trang 3)
* [**Bảng 1.4:** Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)](#bảng-14-phân-tích-đặc-tính-dữ-liệu-lớn-theo-mô-hình-5vs-big-data-5vs-framework) (Trang 8)
* [**Bảng 1.5:** Từ điển 11 biến số cốt lõi trong chuỗi cung ứng (Data Dictionary)](#bảng-15-từ-điển-11-biến-số-cốt-lõi-trong-chuỗi-cung-ứng-data-dictionary) (Trang 9)
* [**Bảng 3.1:** Thống kê tỷ lệ trễ hạn theo Phương thức vận chuyển (Shipping Mode)](#bảng-31-tỷ-lệ-trễ-hạn-theo-phương-thức-vận-chuyển) (Trang 11)
* [**Bảng 3.2:** Đánh giá hiệu suất 5 hãng vận tải đối tác 3PL (Carrier Partner)](#bảng-32-so-sánh-tỷ-lệ-trễ-hạn-giữa-các-đơn-vị-vận-tải-đối-tác-3pl) (Trang 12)
* [**Bảng 3.3:** Mối quan hệ giữa cảnh báo cảm biến IoT và nguy cơ giao trễ](#bảng-33-mối-quan-hệ-giữa-cảnh-báo-cảm-biến-iot-và-nguy-cơ-giao-trễ) (Trang 12)
* [**Bảng 3.4:** Xếp hạng rủi ro trễ hẹn bằng Window Function (DENSE_RANK)](#bảng-34-xếp-hạng-rủi-ro-trễ-hẹn-bằng-window-function-dense_rank-theo-cơ-sở-sản-xuất) (Trang 13)
* [**Bảng 4.1:** Bảng tổng hợp kết quả đánh giá kỹ thuật mô hình Random Forest](#bảng-41-so-sánh-hiệu-năng-các-thuật-toán-học-máy-phân-tán-trên-spark-mllib) (Trang 14)
* [**Bảng 4.2:** Quản trị các lô hàng giá trị cao trích xuất từ tầng Gold Delta Table](#bảng-42-quản-trị-các-lô-hàng-giá-trị-cao-trích-xuất-từ-tầng-gold-delta-table) (Trang 15)
* [**Bảng 4.5:** Trọng số tầm quan trọng của Top 10 đặc trưng (Feature Importances)](#bảng-45-top-10-đặc-trưng-ảnh-hưởng-nhiều-nhất-đến-rủi-ro-trễ-hẹn-từ-random-forest) (Trang 16)

'''
md_text = re.sub(old_tables_pattern, new_tables, md_text)

old_figs_pattern = r'## DANH MỤC HÌNH ẢNH \(LIST OF FIGURES\)[\s\S]*?(?=---\n\n## CHƯƠNG 1)'
new_figs = '''## DANH MỤC HÌNH ẢNH (LIST OF FIGURES)

* [**Hình 3.1:** Biểu đồ tỷ lệ trễ hạn theo phương thức vận chuyển trích xuất từ Databricks](#hình-31-biểu-đồ-tỷ-lệ-trễ-hạn-theo-phương-thức-vận-chuyển-trích-xuất-từ-databricks) (Trang 11)
* [**Hình 4.1:** Biểu đồ Top 10 đặc trưng ảnh hưởng nhiều nhất đến rủi ro trễ hẹn](#hình-41-biểu-đồ-top-10-đặc-trưng-ảnh-hưởng-nhiều-nhất-đến-rủi-ro-trễ-hẹn) (Trang 16)
* [**Hình 4.2:** Giao diện Trung tâm Dự báo & Điều phối Đơn hàng (Tab 1: Live Simulator)](#hình-42-giao-diện-trung-tâm-dự-báo--điều-phối-đơn-hàng-tab-1-live-simulator) (Trang 17)
* [**Hình 4.3:** Bảng Quản trị Lô hàng Giá trị cao trích xuất từ tầng Gold Delta Table (Tab 2)](#hình-43-bảng-quản-trị-lô-hàng-giá-trị-cao-trích-xuất-từ-tầng-gold-delta-table-tab-2) (Trang 17)
* [**Hình 4.4:** Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ (Tab 4: Spark SQL EDA)](#hình-44-bảng-điều-khiển-trực-quan-hóa-số-liệu-phân-tích-nghiệp-vụ-chuỗi-cung-ứng-tab-4-spark-sql-eda) (Trang 18)
* [**Hình 4.5:** Số hóa Ba Chiến lược Hành động Quản trị SCM trên Hệ thống (Tab 5)](#hình-45-số-hóa-ba-chiến-lược-hành-động-quản-trị-scm-trên-hệ-thống-tab-5) (Trang 18)

'''
md_text = re.sub(old_figs_pattern, new_figs, md_text)

# Xuống dòng sau các đề mục chữ đậm (p_win_exp, p_iot_exp, p_ml_eval, p_sim_exp, ...)
md_text = md_text.replace(
    '**Phân tích kết quả xếp hạng định tuyến Spark SQL:** Kỹ thuật Spark SQL Window Function DENSE_RANK()',
    '**Phân tích kết quả xếp hạng định tuyến Spark SQL:**\\n\\nKỹ thuật Spark SQL Window Function DENSE_RANK()'
)
md_text = md_text.replace(
    '**Phân tích chuyên sâu về tác động của cảm biến IoT:** Dữ liệu thực nghiệm chứng minh',
    '**Phân tích chuyên sâu về tác động của cảm biến IoT:**\\n\\nDữ liệu thực nghiệm chứng minh'
)
md_text = md_text.replace(
    '**Đánh giá năng lực mô hình:** Chỉ số ROC-AUC đạt 0.8873',
    '**Đánh giá năng lực mô hình:**\\n\\nChỉ số ROC-AUC đạt 0.8873'
)
md_text = md_text.replace(
    '**Thực nghiệm mô phỏng đơn hàng mới SEC-TEST-999999:** Lô hàng điện thoại Galaxy S26 Ultra 1TB',
    '**Thực nghiệm mô phỏng đơn hàng mới SEC-TEST-999999:**\\n\\nLô hàng điện thoại Galaxy S26 Ultra 1TB'
)

# Thay thế nội dung phần 5.3 (Hạn chế tồn tại chuẩn học thuật)
old_53_pattern = r'\*\s+\*\*Những hạn chế còn tồn tại của đề tài:\*\*.*?\n'
new_53 = '''*   **Những hạn chế còn tồn tại của đề tài:**  
    Do rào cản nghiêm ngặt về bảo mật dữ liệu thương mại và bí mật kinh doanh cốt lõi của Tập đoàn Samsung Electronics, đề tài được xây dựng và kiểm chứng trên bộ dữ liệu mô phỏng chuẩn hóa (Synthetic Benchmark Dataset) theo quy chuẩn nghiên cứu quốc tế thay vì trích xuất trực tiếp từ hệ thống ERP/SCM thực tế nội bộ của doanh nghiệp. Mặc dù bộ dữ liệu đã được tinh chỉnh công phu nhằm tái hiện sát thực nhất các quy luật logistics toàn cầu (cự ly vận chuyển, tỷ lệ sự cố cảm biến IoT, các nút thắt hải quan và tính chất mùa vụ), mô hình vẫn chưa thể phản ánh trọn vẹn những biến động bất định phát sinh từ thực tế vận hành như thiên tai bất ngờ, đình công tại các cảng trung chuyển quốc tế, hoặc các thay đổi đột ngột về chính sách thủ tục xuất nhập khẩu tại từng quốc gia sở tại. Do đó, các kết quả dự báo và khuyến nghị trong đồ án mang ý nghĩa cung cấp khung phương pháp luận khoa học và giải pháp công nghệ định hướng cho doanh nghiệp, hơn là số liệu đo lường tuyệt đối trong môi trường sản xuất thực địa.
'''
md_text = re.sub(old_53_pattern, new_53, md_text)

with open(md_path, 'w', encoding='utf-8') as f:
    f.write(md_text)

print(f"[OK] Đã đồng bộ thành công file: {md_path}")

# 2. CẬP NHẬT 04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd
qmd_path = '04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd'
with open(qmd_path, 'r', encoding='utf-8') as f:
    qmd_text = f.read()

# Bỏ dòng mã số đề tài nếu có
qmd_text = re.sub(r'\*\s+\*\*Mã số đề tài:\*\*.*?\n', '', qmd_text)
qmd_text = re.sub(r'\s*\(\d+%\s*ĐIỂM\)', '', qmd_text, flags=re.IGNORECASE)

# Xuống dòng sau các đề mục chữ đậm
qmd_text = qmd_text.replace(
    '**Phân tích kết quả xếp hạng định tuyến Spark SQL:** Kỹ thuật Spark SQL Window Function DENSE_RANK()',
    '**Phân tích kết quả xếp hạng định tuyến Spark SQL:**\\n\\nKỹ thuật Spark SQL Window Function DENSE_RANK()'
)
qmd_text = qmd_text.replace(
    '**Phân tích chuyên sâu về tác động của cảm biến IoT:** Dữ liệu thực nghiệm chứng minh',
    '**Phân tích chuyên sâu về tác động của cảm biến IoT:**\\n\\nDữ liệu thực nghiệm chứng minh'
)
qmd_text = qmd_text.replace(
    '**Đánh giá năng lực mô hình:** Chỉ số ROC-AUC đạt 0.8873',
    '**Đánh giá năng lực mô hình:**\\n\\nChỉ số ROC-AUC đạt 0.8873'
)
qmd_text = qmd_text.replace(
    '**Thực nghiệm mô phỏng đơn hàng mới SEC-TEST-999999:** Lô hàng điện thoại Galaxy S26 Ultra 1TB',
    '**Thực nghiệm mô phỏng đơn hàng mới SEC-TEST-999999:**\\n\\nLô hàng điện thoại Galaxy S26 Ultra 1TB'
)

# Cập nhật phần 5.3
qmd_text = re.sub(old_53_pattern, new_53, qmd_text)

with open(qmd_path, 'w', encoding='utf-8') as f:
    qmd_text = qmd_text

with open(qmd_path, 'w', encoding='utf-8') as f:
    f.write(qmd_text)

print(f"[OK] Đã đồng bộ thành công file: {qmd_path}")
