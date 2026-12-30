# BÁO CÁO ĐỒ ÁN CUỐI KHÓA BIG DATA (BÁO CÁO CHÍNH THỨC)

> **ĐỀ TÀI:** DỰ ĐOÁN RỦI RO GIAO HÀNG TRỄ (LATE DELIVERY RISK PREDICTION) TRONG CHUỖI CUNG ỨNG THIẾT BỊ ĐIỆN TỬ TOÀN CẦU CỦA SAMSUNG ELECTRONICS  
> **Giảng viên hướng dẫn:** Trần Mạnh Tường  
> **Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
> **MSSV:** 2403700115  
> **Trường:** Trường Đại học Quản lý và Công nghệ TPHCM  
> **Khóa học:** BigData UFM_BD2 (Chương trình Samsung Innovation Campus - SIC)  
> **Nền tảng thực thi:** Databricks Lakehouse Platform (Databricks Community Edition)  
> **Kiến trúc luồng dữ liệu:** Medallion Architecture (Bronze - Silver - Gold Delta Tables)  
> **Quy mô tập dữ liệu:** 500.000 bản ghi chuỗi cung ứng, 22 thuộc tính (133.5 MB)  
> **🌐 Link Truy Cập Dashboard Online (Mọi thiết bị):** [https://deal-college-themes-newly.trycloudflare.com](https://deal-college-themes-newly.trycloudflare.com)

---

## 🗂️ CẤU TRÚC THƯ MỤC DỰ ÁN ĐÃ ĐƯỢC QUY HOẠCH GỌN GÀNG

### 📁 [01_Du_Lieu/](file:///d:/Ai/BD2/DO%20AN/01_Du_Lieu)
*   **[Samsung_Electronics_Supply_Chain_500K.csv](file:///d:/Ai/BD2/DO%20AN/01_Du_Lieu/Samsung_Electronics_Supply_Chain_500K.csv):** Tập dữ liệu lớn 500.000 dòng, 22 cột, dung lượng 133.5 MB, sẵn sàng nạp trực tiếp lên DBFS của Databricks.
*   **[generate_electronics_supply_chain_dataset.py](file:///d:/Ai/BD2/DO%20AN/01_Du_Lieu/generate_electronics_supply_chain_dataset.py):** Kịch bản Python tự động sinh tập dữ liệu (có thể mở rộng lên 1.000.000 dòng nếu cần).

### 📁 [02_Code_Databricks/](file:///d:/Ai/BD2/DO%20AN/02_Code_Databricks) *(Nộp riêng cho Thầy)*
*   **[Do_An_BigData_Late_Delivery_Databricks.ipynb](file:///d:/Ai/BD2/DO%20AN/02_Code_Databricks/Do_An_BigData_Late_Delivery_Databricks.ipynb):** File Databricks/Jupyter Notebook hoàn chỉnh gồm 5 bước (Bronze Ingestion $\rightarrow$ Silver Cleaning $\rightarrow$ Spark SQL KPIs $\rightarrow$ Spark MLlib Pipeline $\rightarrow$ Gold Storage & Insights) có đầy đủ thông tin GVHD Trần Mạnh Tường, SV Đinh Nguyễn Huyền Trang và Ghi chú nguồn dữ liệu.
*   **[create_notebook_databricks.py](file:///d:/Ai/BD2/DO%20AN/02_Code_Databricks/create_notebook_databricks.py):** Script tự động tạo và cập nhật file notebook.

### 📁 [03_Bao_Cao_Tieu_Luan/](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan) *(Đảm bảo $\le 40$ trang)*
*   **[BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx):** Văn bản Word BÁO CÁO CHÍNH THỨC hoàn chỉnh (đầy đủ Lời Cảm ơn Thầy Trần Mạnh Tường, Ghi chú nguồn dữ liệu, 5 chương phân tích, bảng biểu ML, giải pháp kinh doanh).
*   **[BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.md):** Bản toàn văn báo cáo chính thức định dạng Markdown.
*   **[export_bao_cao_chinh_thuc_docx.py](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/export_bao_cao_chinh_thuc_docx.py):** Script tự động xuất file Word chuẩn học thuật.

### 📁 [04_Tai_Lieu_QMD/](file:///d:/Ai/BD2/DO%20AN/04_Tai_Lieu_QMD) *(Hồ sơ xuất file Quarto Markdown theo yêu cầu của Thầy)*
*   **[Do_An_BigData_Late_Delivery.qmd](file:///d:/Ai/BD2/DO%20AN/04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd):** Toàn văn báo cáo khoa học Quarto Markdown tích hợp code chunk PySpark/Spark SQL có đầy đủ thông tin GVHD và tác giả.
*   **[Data_Codebook_Phu_Luc.qmd](file:///d:/Ai/BD2/DO%20AN/04_Tai_Lieu_QMD/Data_Codebook_Phu_Luc.qmd):** Phụ lục Từ điển dữ liệu (Data Codebook) giải thích chi tiết ý nghĩa 22 thuộc tính và quy trình kỹ thuật.

### 📁 [05_Tai_Lieu_Tham_Khao/](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao)
*   **[project.pdf](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/project.pdf):** Tài liệu gốc quy định của Bộ môn, hướng dẫn kỹ thuật Databricks, Rubric chấm điểm và Danh mục 30 đề tài đồ án cuối khóa.
*   **[Cam_nang_BigData_Logistics.md](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/Cam_nang_BigData_Logistics.md):** Cẩm nang chiến lược học tập và định hướng nghề nghiệp Logistics - Big Data.
*   **[Danh_Sach_Skills_Logistics_ML_Do_An.xlsx](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/Danh_Sach_Skills_Logistics_ML_Do_An.xlsx):** Bảng tra cứu các kỹ năng AI/ML chuyên sâu cho Logistics.
*   **[160_Baitoan_BigData_Logistics_Full.xlsx](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/160_Baitoan_BigData_Logistics_Full.xlsx):** Từ điển 160 bài toán ứng dụng Big Data trong Logistics.
*   **[100_Baitoan_BigData_Logistics.xlsx](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/100_Baitoan_BigData_Logistics.xlsx):** Tuyển tập 100 bài toán Big Data Logistics cơ sở.
*   **[huongdan_hoc_bigdata.md](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/huongdan_hoc_bigdata.md) & [walkthrough_bigdata.md](file:///d:/Ai/BD2/DO%20AN/05_Tai_Lieu_Tham_Khao/walkthrough_bigdata.md):** Hướng dẫn các câu lệnh SQL phân tích trễ hạn và luồng dữ liệu lớn.
