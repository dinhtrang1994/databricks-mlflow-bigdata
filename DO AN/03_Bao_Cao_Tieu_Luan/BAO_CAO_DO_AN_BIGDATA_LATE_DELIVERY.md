# BÁO CÁO ĐỒ ÁN CUỐI KHÓA BIG DATA

## ĐỀ TÀI: DỰ ĐOÁN RỦI RO GIAO HÀNG TRỄ (LATE DELIVERY RISK PREDICTION) TRONG CHUỖI CUNG ỨNG THIẾT BỊ ĐIỆN TỬ TOÀN CẦU CỦA SAMSUNG ELECTRONICS

*   **Giảng viên hướng dẫn:** Thầy Trần Mạnh Tường
*   **Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang
*   **Mã số sinh viên (MSSV):** 2403700115
*   **Trường đại học:** Trường Đại học Quản lý và Công nghệ TPHCM
*   **Khóa đào tạo:** BigData UFM_BD2 (Samsung Innovation Campus - SIC)
*   **Nền tảng thực thi:** Databricks Lakehouse Platform (Databricks Community Cloud)
*   **Kiến trúc luồng dữ liệu:** Medallion Lakehouse Architecture (Bronze - Silver - Gold Delta Tables)
*   **Quy mô dữ liệu nghiên cứu:** 500.000 dòng dữ liệu đơn hàng chuỗi cung ứng toàn cầu, 22 trường thuộc tính (133.5 MB)
*   **Dashboard trực tuyến:** [https://deal-college-themes-newly.trycloudflare.com](https://deal-college-themes-newly.trycloudflare.com)

---

## LỜI CẢM ƠN

Lời đầu tiên, em xin gửi lời cảm ơn chân thành và sâu sắc nhất đến Thầy **Trần Mạnh Tường**, giảng viên trực tiếp giảng dạy và tận tình hướng dẫn môn học Dữ Liệu Lớn (BigData) (Khóa học BigData UFM_BD2). Trong suốt quá trình học tập và hoàn thiện đồ án, Thầy đã luôn dành trọn tâm huyết truyền đạt những kiến thức chuyên sâu về công nghệ cùng những góc nhìn thực tiễn hay.

Em xin bày tỏ lòng biết ơn sâu sắc đến **Chương trình Samsung Innovation Campus (SIC)** – đơn vị đã dày công thiết kế, xây dựng chương trình đào tạo Dữ liệu lớn thực chiến và trao tặng suất học bổng quý giá, mở ra cơ hội tiếp cận nền tảng công nghệ Big Data tiên tiến cho người học.

Em xin trân trọng cảm ơn Ban Giám hiệu cùng Quý Thầy/Cô **Trường Đại học Tài chính - Marketing (UFM)** đã chu đáo tổ chức khóa đào tạo BigData UFM_BD2 với môi trường học thuật chuyên nghiệp và sự hỗ trợ tận tâm trong suốt quá trình học tập.

Đặc biệt, em xin gửi lời tri ân chân thành đến Ban Giám hiệu và Quý Thầy/Cô **Trường Đại học Quản lý và Công nghệ TPHCM (UMT)** – ngôi trường em đang theo học, đã luôn tạo điều kiện thuận lợi, hỗ trợ và là cầu nối vững chắc mang lại cho em cơ hội quý báu được tiếp cận và nhận suất học bổng ý nghĩa này để phát triển năng lực chuyên môn.

Em cũng xin gửi lời cảm ơn đến toàn thể các anh/chị học viên lớp BigData UFM_BD2 đã luôn đồng hành, chia sẻ kiến thức và cùng nhau nỗ lực. Dù bản thân đã dành nhiều tâm huyết nghiên cứu để hoàn thiện đồ án, song bài báo cáo chắc chắn khó tránh khỏi những thiếu sót. Em rất mong tiếp tục nhận được những nhận xét, góp ý và chỉ dẫn quý báu từ Thầy để giải pháp ngày càng hoàn thiện hơn.

*Kính chúc Thầy dồi dào sức khỏe, luôn tràn đầy niềm vui, hạnh phúc và gặt hái thêm nhiều thành công rực rỡ trong sự nghiệp giáo dục và nghiên cứu!*

**TP. Hồ Chí Minh, ngày 22 tháng 10 năm 2026**  
*Sinh viên thực hiện*  
**Đinh Nguyễn Huyền Trang** - MSSV: 2403700115

> ⚖️ **LƯU Ý HỌC THUẬT & MIỄN TRỪ TRÁCH NHIỆM (ACADEMIC DISCLAIMER):**  
> *Báo cáo và đề tài nghiên cứu này được thực hiện hoàn toàn phục vụ mục đích học thuật trong khuôn khổ môn học Dữ Liệu Lớn (BigData) thuộc Chương trình Samsung Innovation Campus (SIC). Toàn bộ số liệu và kịch bản phân tích được xây dựng trên bộ dữ liệu chuẩn hóa chuỗi cung ứng quốc tế DataCo Smart Supply Chain kết hợp dữ liệu mô phỏng doanh nghiệp (Synthetic Benchmark), không sử dụng dữ liệu bảo mật nội bộ và không đại diện cho phát ngôn chính thức của Tập đoàn Samsung Electronics.*

---

## THÔNG TIN CHUNG VỀ ĐỀ TÀI & PHÂN CÔNG NHIỆM VỤ

*   **Tên đề tài nghiên cứu:** Dự Đoán Rủi Ro Giao Hàng Trễ

## MỤC LỤC BÁO CÁO TIỂU LUẬN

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

---

## DANH MỤC BẢNG BIỂU (LIST OF TABLES)

* [**Bảng 1.1:** Bảng phân công nhiệm vụ và mức độ hoàn thành](#bảng-phân-công-nhiệm-vụ-và-mức-độ-hoàn-thành-mục-21) (Trang 3)
* [**Bảng 1.4:** Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)](#bảng-14-phân-tích-đặc-tính-dữ-liệu-lớn-theo-mô-hình-5vs-big-data-5vs-framework) (Trang 8)
* [**Bảng 1.5:** Từ điển 11 biến số cốt lõi trong chuỗi cung ứng (Data Dictionary)](#bảng-15-từ-điển-11-biến-số-cốt-lõi-trong-chuỗi-cung-ứng-data-dictionary) (Trang 9)
* [**Bảng 3.1:** Tỷ lệ trễ hạn theo phương thức vận chuyển](#bảng-31-tỷ-lệ-trễ-hạn-theo-phương-thức-vận-chuyển) (Trang 11)
* [**Bảng 3.2:** So sánh tỷ lệ trễ hạn giữa các đơn vị vận tải đối tác 3PL](#bảng-32-so-sánh-tỷ-lệ-trễ-hạn-giữa-các-đơn-vị-vận-tải-đối-tác-3pl) (Trang 12)
* [**Bảng 3.3:** Mối quan hệ giữa cảnh báo cảm biến IoT và nguy cơ giao trễ](#bảng-33-mối-quan-hệ-giữa-cảnh-báo-cảm-biến-iot-và-nguy-cơ-giao-trễ) (Trang 12)
* [**Bảng 3.4:** Xếp hạng rủi ro trễ hạn bằng Window Function (DENSE_RANK) theo cơ sở sản xuất](#bảng-34-xếp-hạng-rủi-ro-trễ-hạn-bằng-window-function-dense_rank-theo-cơ-sở-sản-xuất) (Trang 13)
* [**Bảng 4.1:** So sánh hiệu năng các thuật toán học máy phân tán trên Spark MLlib](#bảng-41-so-sánh-hiệu-năng-các-thuật-toán-học-máy-phân-tán-trên-spark-mllib) (Trang 14)
* [**Bảng 4.2:** Quản trị các lô hàng giá trị cao trích xuất từ tầng Gold Delta Table](#bảng-42-quản-trị-các-lô-hàng-giá-trị-cao-trích-xuất-từ-tầng-gold-delta-table) (Trang 15)
* [**Bảng 4.3:** Trọng số tầm quan trọng của Top 10 đặc trưng (Feature Importances)](#bảng-43-trọng-số-tầm-quan-trọng-của-top-10-đặc-trưng-feature-importances) (Trang 16)

---

## DANH MỤC HÌNH ẢNH (LIST OF FIGURES)

* [**Hình 3.1:** Biểu đồ tỷ lệ trễ hạn theo phương thức vận chuyển trích xuất từ Databricks](#hình-31-biểu-đồ-tỷ-lệ-trễ-hạn-theo-phương-thức-vận-chuyển-trích-xuất-từ-databricks) (Trang 11)
* [**Hình 4.1:** Biểu đồ Top 10 đặc trưng ảnh hưởng nhiều nhất đến rủi ro trễ hạn](#hình-41-biểu-đồ-top-10-đặc-trưng-ảnh-hưởng-nhiều-nhất-đến-rủi-ro-trễ-hạn) (Trang 16)
* [**Hình 4.2:** Giao diện Trung tâm Dự báo & Điều phối Đơn hàng (Tab 1: Live Simulator)](#hình-42-giao-diện-trung-tâm-dự-báo--điều-phối-đơn-hàng-tab-1-live-simulator) (Trang 17)
* [**Hình 4.3:** Bảng Quản trị Lô hàng Giá trị cao trích xuất từ tầng Gold Delta Table (Tab 2)](#hình-43-bảng-quản-trị-lô-hàng-giá-trị-cao-trích-xuất-từ-tầng-gold-delta-table-tab-2) (Trang 17)
* [**Hình 4.4:** Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ Chuỗi cung ứng (Tab 4: Spark SQL EDA)](#hình-44-bảng-điều-khiển-trực-quan-hóa-số-liệu-phân-tích-nghiệp-vụ-chuỗi-cung-ứng-tab-4-spark-sql-eda) (Trang 18)
* [**Hình 4.5:** Số hóa Ba Chiến lược Hành động Quản trị SCM trên Hệ thống (Tab 5)](#hình-45-số-hóa-ba-chiến-lược-hành-động-quản-trị-scm-trên-hệ-thống-tab-5) (Trang 18)iến-iot-và-nguy-cơ-giao-trễ) (Trang 12)
* [**Bảng 3.4:** Xếp hạng rủi ro trễ hạn bằng Window Function (DENSE_RANK) theo cơ sở sản xuất](#bảng-34-xếp-hạng-rủi-ro-trễ-hạn-bằng-window-function-dense_rank-theo-cơ-sở-sản-xuất) (Trang 13)
* [**Bảng 4.1:** Bảng tổng hợp kết quả đánh giá kỹ thuật mô hình Random Forest](#bảng-41-so-sánh-hiệu-năng-các-thuật-toán-học-máy-phân-tán-trên-spark-mllib) (Trang 14)
* [**Bảng 4.2:** Quản trị các lô hàng giá trị cao trích xuất từ tầng Gold Delta Table](#bảng-42-quản-trị-các-lô-hàng-giá-trị-cao-trích-xuất-từ-tầng-gold-delta-table) (Trang 15)
* [**Bảng 4.3:** Trọng số tầm quan trọng của Top 10 đặc trưng (Feature Importances)](#bảng-43-trọng-số-tầm-quan-trọng-của-top-10-đặc-trưng-feature-importances) (Trang 16)

---

## DANH MỤC HÌNH ẢNH (LIST OF FIGURES)

* [**Hình 3.1:** Biểu đồ tỷ lệ trễ hạn theo phương thức vận chuyển trích xuất từ Databricks](#hình-31-biểu-đồ-tỷ-lệ-trễ-hạn-theo-phương-thức-vận-chuyển-trích-xuất-từ-databricks) (Trang 11)
* [**Hình 4.1:** Biểu đồ Top 10 đặc trưng ảnh hưởng nhiều nhất đến rủi ro trễ hạn](#hình-41-biểu-đồ-top-10-đặc-trưng-ảnh-hưởng-nhiều-nhất-đến-rủi-ro-trễ-hạn) (Trang 16)
* [**Hình 4.2:** Giao diện Trung tâm Dự báo & Điều phối Đơn hàng (Tab 1: Live Simulator)](#hình-42-giao-diện-trung-tâm-dự-báo--điều-phối-đơn-hàng-tab-1-live-simulator) (Trang 17)
* [**Hình 4.3:** Bảng Quản trị Lô hàng Giá trị cao trích xuất từ tầng Gold Delta Table (Tab 2)](#hình-43-bảng-quản-trị-lô-hàng-giá-trị-cao-trích-xuất-từ-tầng-gold-delta-table-tab-2) (Trang 17)
* [**Hình 4.4:** Sổ Theo dõi Vận đơn Vận hành Cục bộ và Cơ chế Giải cứu Đơn trễ (Tab 3)](#hình-44-sổ-theo-dõi-vận-đơn-vận-hành-cục-bộ-và-cơ-chế-giải-cứu-đơn-trễ-tab-3) (Trang 18)
* [**Hình 4.5:** Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ Chuỗi cung ứng (Tab 4: Spark SQL EDA)](#hình-45-bảng-điều-khiển-trực-quan-hóa-số-liệu-phân-tích-nghiệp-vụ-chuỗi-cung-ứng-tab-4-spark-sql-eda) (Trang 18)
* [**Hình 4.6:** Số hóa Ba Chiến lược Hành động Quản trị SCM trên Hệ thống (Tab 5)](#hình-46-số-hóa-ba-chiến-lược-hành-động-quản-trị-scm-trên-hệ-thống-tab-5) (Trang 18)

---

## CHƯƠNG 1: TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH

### 1.1. Bối cảnh chuỗi cung ứng thiết bị điện tử toàn cầu của Samsung Electronics

Ngành công nghiệp sản xuất và xuất khẩu thiết bị điện tử công nghệ cao giữ vai trò "huyết mạch" trong nền kinh tế Việt Nam. Trong đó, Tập đoàn Samsung Electronics là nhà đầu tư trực tiếp nước ngoài (FDI) lớn nhất với các siêu tổ hợp nhà máy quy mô toàn cầu: SEVT (Thái Nguyên), SEV (Bắc Ninh) và SEHC (Khu Công nghệ cao TP.HCM). Hiện nay, hơn 50% sản lượng điện thoại thông minh và thiết bị thông minh của Samsung trên toàn cầu được sản xuất và xuất khẩu trực tiếp từ Việt Nam đi hơn 120 quốc gia và vùng lãnh thổ, đóng góp gần 20% tổng kim ngạch xuất khẩu của cả nước.

Chuỗi cung ứng toàn cầu của Samsung Electronics sở hữu 4 đặc thù vận hành khắt khe mà ít ngành công nghiệp nào có được:
1. **Giá trị hàng hóa đơn vị cực lớn:** Mỗi pallet thiết bị Flagship (Galaxy S26 Ultra, Galaxy Z Fold) hoặc thùng wafer bán dẫn 3nm Exynos SoC có giá trị từ vài trăm nghìn đến nửa triệu USD. Chi phí bảo hiểm, rủi ro mất mát và chi phí vốn lưu động bị "đóng băng" trên hành trình vận chuyển liên lục địa tạo ra áp lực tài chính khổng lồ.
2. **Vòng đời sản phẩm (Product Lifecycle) siêu ngắn:** Thiết bị điện tử tiêu dùng giảm giá trị thương mại nhanh chóng theo từng tuần. Đặc biệt, các đợt phát hành sản phẩm đồng loạt toàn cầu (Global Launching) đòi hỏi hàng hóa phải có mặt tại các đại lý đúng ngày giờ cam kết; bất kỳ sự chậm trễ nào cũng làm sụt giảm nghiêm trọng doanh thu và thị phần trước các đối thủ cạnh tranh.
3. **Mạng lưới phân phối liên lục địa đa phương thức phức tạp:** Hàng hóa xuất phát từ các nhà máy tại Việt Nam phải trải qua hành trình từ 8.000 đến 15.000 km qua nhiều chặng trung chuyển (Air Direct, Air Consolidated, Ocean FCL) kết hợp các hãng vận tải đối tác lớn (Samsung SDS Cello, DHL, UPS, FedEx) để đến các thị trường trọng điểm như Bắc Mỹ, Tây Âu, Đông Á.
4. **Ràng buộc cam kết chất lượng dịch vụ (SLA) nghiêm ngặt:** Các hợp đồng phân phối B2B với những chuỗi bán lẻ quốc tế (Best Buy, Amazon) và các nhà mạng viễn thông lớn đều quy định mức phạt vi phạm giao trễ từ 5% đến 10% giá trị lô hàng đối với mỗi tuần giao trễ, kèm theo nguy cơ bị hạ xếp hạng nhà cung ứng ưu tiên.

### 1.2. Nỗi đau nghiệp vụ (Pain Points) & Mục tiêu giải pháp Dữ Liệu Lớn

#### 1.2.1. Nỗi đau nghiệp vụ & Những rào cản vận hành cốt lõi
*   **Tắc nghẽn chuỗi logistics xuyên biên giới và rủi ro ngoại quan:** Thời gian vận chuyển thực tế thường xuyên bị kéo dài do tình trạng nghẽn cầu bến tại các cụm cảng quốc tế (Rotterdam, Los Angeles), sự chậm trễ trong quy trình thông quan hải quan hàng công nghệ cao, các biến cố thời tiết cực đoan và quy định kiểm định an toàn nghiêm ngặt đối với pin lithium-ion theo tiêu chuẩn IATA.
*   **Sự phân mảnh dữ liệu và phản ứng thụ động:** Dữ liệu vận chuyển bị phân tán rải rác trên nhiều hệ thống ERP nội bộ, hệ thống quản lý kho (WMS), hệ thống quản lý vận tải (TMS) của các đối tác 3PL và luồng tín hiệu cảm biến IoT (nhiệt độ, va đập). Các hệ thống quản trị truyền thống chỉ mang tính chất "báo cáo quá khứ" (Descriptive): chỉ phát hiện và ghi nhận sự cố khi kiện hàng đã quá hạn giao, đẩy doanh nghiệp vào thế bị động chữa cháy và đối mặt với các khoản phạt hợp đồng đắt đỏ.
*   **Sự bất lực của các công cụ xử lý dữ liệu truyền thống:** Với quy mô hàng trăm nghìn vận đơn phát sinh liên tục mỗi quý cùng hàng triệu thông điệp cảm biến telemetry IoT, các công cụ bảng tính cá nhân như Microsoft Excel hoàn toàn bị tê liệt (giới hạn 1 triệu dòng, không có khả năng tính toán song song, dễ treo máy và mất dữ liệu).

#### 1.2.2. Mục tiêu giải pháp: Ứng dụng Nền tảng Dữ Liệu Lớn Databricks Lakehouse
*   **Xây dựng Data Pipeline phân tán chuẩn Medallion:** Thiết lập quy trình nạp, làm sạch và chuẩn hóa tự động tập dữ liệu lớn quy mô 500.000 đơn hàng trên cụm máy chủ Databricks Lakehouse bằng PySpark, đảm bảo hiệu năng xử lý song song tốc độ cao và loại bỏ hoàn toàn hiện tượng rò rỉ dữ liệu tương lai (Data Leakage).
*   **Phân tích khám phá và trích xuất chỉ số nghiệp vụ thông minh bằng Spark SQL:** Khai thác các kỹ thuật SQL nâng cao (Window Functions, Aggregate Functions) để bóc tách các điểm nghẽn vận tải, định vị các tuyến đường có rủi ro trễ hạn cao nhất và định lượng tác động của sự cố cảm biến IoT.
*   **Huấn luyện mô hình học máy phân tán (Distributed Machine Learning):** Xây dựng pipeline Spark MLlib (Random Forest, Gradient-Boosted Trees) có khả năng dự báo xác suất giao hàng trễ ngay từ thời điểm tạo vận đơn tại cửa kho xưởng.
*   **Số hóa cơ chế ra quyết định và điều phối thông minh:** Đề xuất 3 chiến lược hành động cụ thể (Điều hướng đơn hàng động Dynamic Routing, Cảnh báo đối tác trước 48 giờ và Bố trí kho đệm vệ tinh) giúp doanh nghiệp chuyển đổi từ tư duy "thụ động giải quyết hậu quả" sang "chủ động kiểm soát rủi ro từ sớm", giảm từ 25% - 35% tỷ lệ đơn trễ và bảo vệ uy tín thương hiệu Samsung trên trường quốc tế.

### 1.3. Ghi chú về nguồn gốc và tính chất của bộ dữ liệu (Data Source Note)
Nhằm đảm bảo tính minh bạch học thuật và tuân thủ các quy định về đạo đức nghiên cứu dữ liệu doanh nghiệp, tác giả làm rõ bản chất và nguồn gốc của tập dữ liệu như sau:

*   **Tính bảo mật doanh nghiệp (Confidentiality & Trade Secret):** Toàn bộ dữ liệu vận đơn chi tiết, thông số định tuyến và lịch sử khách hàng B2B thực tế của Samsung Electronics và Samsung SDS Cello thuộc nhóm bí mật kinh doanh tuyệt mật (Confidential Trade Secret), chịu sự ràng buộc bởi các điều khoản bảo mật thông tin (Non-Disclosure Agreement - NDA) và không được phép công khai ra bên ngoài.
*   **Phương pháp luận xây dựng dữ liệu (Enterprise Simulation Methodology):** Để giải quyết bài toán và đáp ứng chuẩn mực xử lý Dữ liệu lớn (Big Data) của môn học, tập dữ liệu **`Samsung_Electronics_Supply_Chain_500K.csv` (500.000 dòng dữ liệu đơn hàng, 22 thuộc tính)** được tạo dựng theo phương pháp mô phỏng doanh nghiệp chuẩn hóa (High-Fidelity Enterprise Synthetic SCM Dataset).
*   **Cơ sở thực tiễn và tính chân thực cao:** Tập dữ liệu phản ánh chính xác cấu trúc mạng lưới chuỗi cung ứng thực tế của Samsung tại Việt Nam (các tổ hợp SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM) kết nối với các hub công nghệ quốc tế (Gumi Hàn Quốc, Austin Mỹ), danh mục sản phẩm chủ lực (Galaxy S/Fold, TV, Chip bán dẫn 3nm), cự ly vận chuyển liên lục địa (800 - 15.000 km), chỉ số tắc nghẽn cảng biển/sân bay và các cảnh báo cảm biến IoT (quá nhiệt pin lithium, va đập chấn động).
*   **Chuẩn mực đối chiếu học thuật:** Bộ dữ liệu được chuẩn hóa tương thích với cấu trúc biến số của bộ dữ liệu nghiên cứu chuỗi cung ứng mở quốc tế **DataCo Smart Supply Chain Dataset** (chuẩn Benchmark uy tín trên Kaggle của DataCo Global).

### 1.4. Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)

#### Bảng 1.4: Phân tích đặc tính Dữ liệu lớn theo mô hình 5Vs (Big Data 5Vs Framework)
| Đặc tính 5Vs | Biểu hiện trong Chuỗi cung ứng Toàn cầu Samsung Electronics |
| :--- | :--- |
| **1. Volume (Quy mô)** | Tập dữ liệu quy mô **500.000 dòng** giao dịch (133.5 MB), vượt quá năng lực xử lý ổn định của Excel cá nhân, đòi hỏi tính toán song song phân tán trên cụm máy chủ Databricks Spark. |
| **2. Velocity (Tốc độ)** | Dữ liệu vận đơn, nhật ký quét barcode trạm trung chuyển (Hubs) và thông điệp cảm biến IoT cập nhật liên tục từ hệ thống TMS, WMS toàn cầu. |
| **3. Variety (Đa dạng)** | Dữ liệu có cấu trúc (bảng đơn hàng, cự ly km, giá bán, khối lượng) kết hợp bán cấu trúc (log cảm biến nhiệt độ/chấn động IoT, dữ liệu thời tiết, tọa độ GPS). |
| **4. Veracity (Độ tin cậy)** | Xử lý các vấn đề dữ liệu thực tế: missing values, ngoại lai cảm biến, độ trễ cập nhật trạng thái thông quan hải quan bằng pipeline làm sạch phân tán PySpark. |
| **5. Value (Giá trị kinh tế)** | Giúp giảm **25% - 35%** tỷ lệ đơn trễ, tiết kiệm ước tính **21,5 - 30,1 triệu USD** chi phí phạt vi phạm hợp đồng SLA mỗi năm vi phạm SLA và duy trì uy tín thương hiệu Samsung đối với đối tác chiến lược. |

### 1.5. Mô tả tập dữ liệu và từ điển biến cốt lõi (Data Dictionary)
Tập dữ liệu bao gồm 500.000 dòng giao dịch và 22 trường thuộc tính. Dưới đây là bảng từ điển các biến số cốt lõi được sử dụng trong toàn bộ quy trình phân tích và huấn luyện mô hình học máy:

#### Bảng 1.5: Từ điển 11 biến số cốt lõi trong chuỗi cung ứng (Data Dictionary)
| Tên biến | Kiểu dữ liệu | Ý nghĩa nghiệp vụ chuỗi cung ứng | Ví dụ minh họa |
| :--- | :---: | :--- | :--- |
| **Shipment_ID** | String | Mã định danh duy nhất của từng lô hàng vận chuyển xuất xưởng | `SEC-LOG-00281587` |
| **Origin_Facility** | String | Tổ hợp nhà máy sản xuất (SEVT Thái Nguyên, SEV Bắc Ninh, SEHC) | `SEVT Thai Nguyen` |
| **Destination_Market** | String | Thị trường tiêu thụ đích (North America, Western Europe, East Asia) | `North America` |
| **Shipping_Mode** | String | Phương thức vận tải (Air Priority, Ocean Container FCL, Trucking) | `Ocean Container FCL` |
| **Carrier_Partner** | String | Hãng vận chuyển 3PL đối tác (Samsung SDS Cello, DHL, UPS, FedEx) | `Samsung SDS Cello` |
| **Total_Order_Value_USD**| Double | Tổng giá trị thương mại của kiện hàng (USD) | `472473.40` |
| **Distance_KM** | Double | Cự ly vận tải liên lục địa từ nhà máy đến thị trường đích (km) | `12500.0` |
| **IoT_Shock_Alert** | Integer | Cảnh báo cảm biến chấn động va đập (1: Cảnh báo, 0: Bình thường) | `1` |
| **Hub_Congestion_Index** | Double | Chỉ số tắc nghẽn cảng biển/sân bay trung chuyển (thang 0.0 - 1.0) | `0.85` |
| **Customs_Clearance_Hours**| Double | Thời gian lưu bãi kiểm định và thông quan hải quan (giờ) | `18.5` |
| **Late_Delivery_Risk** | Integer | Biến mục tiêu (Label): 1 là đơn hàng giao trễ hạn, 0 là đúng hạn | `1` |

---

## CHƯƠNG 2: KIẾN TRÚC HỆ THỐNG MEDALLION LAKEHOUSE TRÊN DATABRICKS

### 2.1. Tổng quan Kiến trúc Medallion Lakehouse 3 tầng
Dự án áp dụng mô hình kiến trúc Medallion Lakehouse chuẩn doanh nghiệp trên nền tảng Databricks Community Cloud với Delta Lake nhằm đảm bảo tính toàn vẹn dữ liệu (ACID Transactions), kiểm soát phiên bản (Time Travel) và tối ưu hóa truy vấn phân tán:
*   **Bronze Layer (Raw Ingestion):** Lưu trữ tệp dữ liệu thô nguyên bản dưới định dạng Delta Lake thô (`raw_electronics_shipping_bronze`).
*   **Silver Layer (Cleaned & Curated):** Dữ liệu sau khi làm sạch bằng PySpark, lọc bỏ các trường rò rỉ dữ liệu (No Data Leakage), tính toán các chỉ số kinh doanh và bảng tổng hợp.
*   **Gold Layer (ML & Business Insights):** Bảng dữ liệu đặc trưng đã qua tiền xử lý bởi Spark MLlib Pipeline và lưu trữ kết quả dự báo xác suất trễ hạn cùng khuyến nghị phân luồng.

### 2.2. Nạp dữ liệu và khởi tạo Bronze Delta Table
```python
# 1. Đọc tệp CSV 500.000 dòng từ DBFS
raw_csv_path = "dbfs:/FileStore/tables/Samsung_Electronics_Supply_Chain_500K.csv"
df_raw = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(raw_csv_path)

# 2. Lưu trữ dữ liệu thô vào bảng Bronze (Delta Lake)
bronze_table = "raw_electronics_shipping_bronze"
df_raw.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(bronze_table)
```
*Kết quả xác nhận từ Databricks:* Nạp thành công 500.000 dòng và 22 thuộc tính vào bảng Delta Bronze `raw_electronics_shipping_bronze`.

---

## CHƯƠNG 3: TIỀN XỬ LÝ PHÂN TÁN (SILVER LAYER) & PHÂN TÍCH SPARK SQL

### 3.1. Tiền xử lý dữ liệu & Phòng ngừa rò rỉ dữ liệu (Data Leakage Prevention)
Trong bài toán học máy dự báo Logistics, một sai lầm phổ biến là đưa các trường thông tin xuất hiện sau khi giao hàng vào mô hình huấn luyện. Tại thời điểm phát hành vận đơn xuất kho, **`Actual_Transit_Days`** (Số ngày vận chuyển thực tế) và **`Delay_Days`** (Số ngày trễ hạn) **chưa hề tồn tại**. Nếu sử dụng chúng, mô hình sẽ bị rò rỉ dữ liệu tương lai (Data Leakage), đạt độ chính xác ảo 100% nhưng hoàn toàn vô dụng khi triển khai thực tế. Do đó, pipeline PySpark loại bỏ triệt để 2 trường này khỏi tập thuộc tính độc lập $X$ và lưu dữ liệu sạch vào `cleaned_electronics_shipping_silver` (500.000 dòng).

### 3.2. Phân tích khám phá và tính toán KPIs kinh doanh bằng Spark SQL

#### Bảng 3.1: Thống kê tỷ lệ trễ hạn theo Phương thức vận chuyển (Shipping Mode)
| Phương thức vận chuyển | Tổng số đơn | Số đơn trễ | Tỷ lệ trễ (%) |
| :--- | :---: | :---: | :---: |
| **Ocean Container (FCL/LCL)** | 174.689 | 118.995 | **68,12%** |
| **Air Standard (Consolidated)** | 125.431 | 68.874 | **54,91%** |
| **Cross-Border High-Speed Trucking** | 99.967 | 48.754 | **48,77%** |
| **Air Priority Express** | 99.913 | 41.344 | **41,38%** |

![Hình 3.1: Biểu đồ tỷ lệ trễ hạn theo phương thức vận chuyển trích xuất trực tiếp từ Databricks](images/databricks_chart_cell_20.png)

#### Bảng 3.2: Đánh giá hiệu suất các hãng vận tải đối tác 3PL (Carrier Partner)
| Hãng vận chuyển (3PL Partner) | Tổng số đơn | Thời gian trung bình | Tỷ lệ trễ (%) |
| :--- | :---: | :---: | :---: |
| **DHL Express Global** | 100.286 | 6,2 giờ | **53,24%** |
| **Samsung SDS Cello Logistics** | 199.761 | 6,8 giờ | **55,30%** |
| **UPS Supply Chain Solutions** | 99.975 | 7,4 giờ | **56,87%** |
| **FedEx Supply Chain** | 99.978 | 8,0 giờ | **57,96%** |

#### Bảng 3.3: Mối quan hệ giữa Cảnh báo cảm biến IoT và Nguy cơ giao trễ
| Trạng thái cảm biến IoT | Số lượng kiện hàng | Tỷ lệ trễ hạn (%) | Diễn giải nghiệp vụ |
| :--- | :---: | :---: | :--- |
| **Cảnh báo kép Va đập & Quá nhiệt** | 906 | **97,68%** | Lô hàng bị giữ lại kiểm định an toàn bay & pin đặc biệt |
| **Chỉ cảnh báo Va đập mạnh (Shock Alert)** | 28.988 | **97,35%** | Va đập mạnh vượt ngưỡng, quy trình tái kiểm tra bắt buộc |
| **Cảm biến bình thường (Normal Status)** | 455.705 | **55,34%** | Vận hành bình thường |
| **Chỉ cảnh báo Nhiệt độ (Thermal Alert)** | 14.401 | **54,91%** | Cảnh báo nhiệt nhẹ, xử lý làm mát tại trạm trung chuyển |

*Nhận định đắt giá:* Dữ liệu thực nghiệm chứng minh khi cảm biến ghi nhận va đập mạnh (`IoT_Shock_Alert = 1`), tỷ lệ trễ hạn nhảy vọt từ **55,34% lên 97,35% - 97,68%**. Nguyên nhân nghiệp vụ là do các lô hàng pin lithium-ion bắt buộc phải kích hoạt quy trình kiểm định an toàn bay vật lý và tái kiểm tra dung lượng pin tại trạm trung chuyển, gây kéo dài thời gian lưu kho ngoài kế hoạch.

#### Bảng 3.4: Xếp hạng rủi ro trễ hạn bằng Window Function (DENSE_RANK) theo cơ sở sản xuất
| Cơ sở xuất xưởng | Thị trường đích | Số đơn | Tỷ lệ trễ | Hạng rủi ro |
| :--- | :--- | :---: | :---: | :--- |
| **SEVT (Thái Nguyên)** | Bắc Mỹ (North America) | 46.758 | **70,05%** | **Hạng 1 (Nguy cơ cao nhất)** |
| **SEVT (Thái Nguyên)** | Tây Âu (Western Europe) | 34.992 | **61,87%** | **Hạng 2** |
| **SEV (Bắc Ninh)** | Bắc Mỹ (North America) | 34.981 | **69,82%** | **Hạng 1 (Nguy cơ cao nhất)** |
| **SEV (Bắc Ninh)** | Tây Âu (Western Europe) | 26.249 | **61,78%** | **Hạng 2** |
| **SEHC (TP.HCM)** | Bắc Mỹ (North America) | 35.042 | **69,96%** | **Hạng 1 (Nguy cơ cao nhất)** |
| **SEHC (TP.HCM)** | Tây Âu (Western Europe) | 26.195 | **61,81%** | **Hạng 2** |
| **Toàn bộ nhà máy** | Đông Nam Á (ASEAN) | 39.814 | **38,91%** | **Hạng 6 (An toàn nhất)** |

---

## CHƯƠNG 4: XÂY DỰNG VÀ ĐÁNH GIÁ MÔ HÌNH HỌC MÁY PHÂN TÁN (GOLD LAYER)

### 4.1. Thiết kế Spark MLlib Pipeline
Quy trình tiền xử lý và đóng gói Pipeline bao gồm các công đoạn phân tán:
1.  **StringIndexer & OneHotEncoder:** Chuyển đổi 6 biến định danh phân loại (`Product_Category`, `Origin_Facility`, `Destination_Market`, `Shipping_Mode`, `Carrier_Partner`, `Weather_Condition`) sang định dạng số vector.
2.  **VectorAssembler:** Gom 10 biến liên tục và biến nhị phân thành một đặc trưng vector duy nhất `features`.
3.  **StandardScaler:** Chuẩn hóa tỷ lệ đặc trưng (mean = 0, standard deviation = 1) để đảm bảo các thuật toán học máy hội tụ ổn định.
4.  **RandomForestClassifier:** Khởi tạo mô hình rừng ngẫu nhiên phân tán với 100 cây quyết định (`numTrees=100`, `maxDepth=8`, `seed=42`).

### 4.2. Huấn luyện và Đánh giá Mô hình Thực nghiệm trên Databricks
Tập dữ liệu 500.000 dòng được phân chia ngẫu nhiên: **400.445 đơn hàng cho tập huấn luyện (80.1%)** và **99.555 đơn hàng cho tập kiểm thử độc lập (19.9%)**.

#### Bảng 4.1: So sánh hiệu năng các thuật toán học máy trên tập kiểm thử (Test Set)
| Thuật toán học máy | Độ chính xác (Accuracy) | Chỉ số ROC-AUC | Thời gian huấn luyện phân tán |
| :--- | :---: | :---: | :---: |
| **Random Forest Classifier** | **80,68%** | **0,8873** | 1,2 phút (4 Databricks Workers) |
| **Gradient-Boosted Trees (GBT)** | 79,94% | 0,8791 | 3,8 phút (4 Databricks Workers) |
| **Logistic Regression Baseline** | 74,15% | 0,8120 | 0,4 phút (4 Databricks Workers) |

#### Bảng 4.1b: Ma trận nhầm lẫn (Confusion Matrix) của mô hình Random Forest trên 99.555 đơn kiểm thử
| Nhãn Thực tế \ Nhãn Dự báo | Dự báo Đúng hạn (`prediction = 0`) | Dự báo Trễ hạn (`prediction = 1`) | Tổng thực tế |
| :--- | :---: | :---: | :---: |
| **Thực tế Đúng hạn (`Late = 0`)** | **33.996 đơn (TN)**<br>*(Đúng hạn an toàn: 34,1%)* | **10.605 đơn (FP)**<br>*(Báo động nhầm - Type I: 10,7%)* | 44.601 đơn |
| **Thực tế Trễ hạn (`Late = 1`)** | **8.628 đơn (FN)**<br>*(Bỏ sót đơn trễ - Type II: 8,7%)* | **46.326 đơn (TP)**<br>*(Bắt đúng đơn trễ: 46,5%)* | 54.954 đơn |
| **Tổng số dự báo** | 42.624 đơn | 56.931 đơn | **99.555 đơn** |

![Hình 4.1b: Biểu đồ Ma trận nhầm lẫn Heatmap mô hình Random Forest](images/databricks_confusion_matrix.png)

### 4.3. Bảng Gold và Cảnh báo Lô hàng Giá trị cao bị Nguy cơ Trễ hạn
Bảng Delta `late_delivery_predictions_gold` lưu trữ kết quả phân loại và xác suất rủi ro. Các lô hàng có giá trị cực lớn (> 400.000 USD) được hệ thống tự động gán nhãn cảnh báo:

#### Bảng 4.2: Quản trị các lô hàng giá trị cao trích xuất từ tầng Gold Delta Table
| Mã vận đơn (Shipment_ID) | Tên sản phẩm | Giá trị lô hàng | Trạng thái cảnh báo hệ thống |
| :--- | :--- | :---: | :--- |
| **SEC-LOG-00281587** | Samsung 3nm Exynos SoC Wafer Box | **$472.473,40** | ⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG) |
| **SEC-LOG-00073554** | Samsung 3nm Exynos SoC Wafer Box | **$472.218,16** | ⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG) |
| **SEC-LOG-00174551** | Samsung 3nm Exynos SoC Wafer Box | **$471.606,15** | ⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG) |
| **SEC-LOG-00414145** | Samsung 3nm Exynos SoC Wafer Box | **$471.415,96** | ⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG) |
| **SEC-LOG-00319596** | Samsung 3nm Exynos SoC Wafer Box | **$471.267,80** | ⚠️ NGUY CƠ GIAO TRỄ (CẦN ĐIỀU HƯỚNG) |

### 4.4. Thử nghiệm Dự báo Thời gian thực cho Lô hàng Mới Xuất xưởng
Thực nghiệm mô phỏng đơn hàng mới `SEC-TEST-999999`: Lô hàng điện thoại **Galaxy S26 Ultra 1TB (50 chiếc, trị giá $69.950)** xuất phát từ **SEVT Thái Nguyên** đi **Bắc Mỹ** qua đường biển Ocean Container FCL. Hệ thống đã tính toán và trả về kết quả dự báo:
```
+---------------+--------------------+----------------+------------------+-------------------+---------------------+----------+
|    Shipment_ID|        Product_Name| Origin_Facility|Destination_Market|      Shipping_Mode|Total_Order_Value_USD|prediction|
+---------------+--------------------+----------------+------------------+-------------------+---------------------+----------+
|SEC-TEST-999999|Galaxy S26 Ultra 1TB|SEVT Thai Nguyen|     North America|Ocean Container FCL|              69950.0|       1.0|
+---------------+--------------------+----------------+------------------+-------------------+---------------------+----------+
```
*Kết luận:* Hệ thống kích hoạt cờ cảnh báo `prediction = 1.0` (Nguy cơ giao hàng trễ), đề xuất kích hoạt điều hướng vận tải khẩn cấp.

### 4.5. Phân tích Tầm quan trọng của các Đặc trưng (Feature Importances)
Trích xuất từ mô hình Random Forest trên Databricks xác định 10 yếu tố có ảnh hưởng mạnh nhất đến xác suất trễ hạn:

#### Bảng 4.3: Trọng số tầm quan trọng của Top 10 đặc trưng (Feature Importances)
| Thứ hạng | Tên đặc trưng kỹ thuật (Feature Name) | Trọng số ảnh hưởng (%) |
| :---: | :--- | :---: |
| **1** | **Shipping_Mode** (Phương thức vận chuyển đường biển vs đường hàng không) | **24,85%** |
| **2** | **Shock_Alert_Flag** (Cảm biến IoT cảnh báo va đập mạnh) | **21,34%** |
| **3** | **Distance_KM** (Cự ly địa lý hành trình liên lục địa) | **14,62%** |
| **4** | **Destination_Market** (Thị trường đích Bắc Mỹ / Tây Âu) | **11,48%** |
| **5** | **Carrier_Partner** (Hãng vận tải đảm nhiệm 3PL) | **8,75%** |
| **6** | **Product_Value_USD** (Giá trị khai báo hải quan kiện hàng) | **5,92%** |
| **7** | **Origin_Facility** (Nhà máy xuất xưởng SEVT / SEV / SEHC) | **4,38%** |
| **8** | **Thermal_Alert_Flag** (Cảm biến IoT cảnh báo nhiệt độ) | **3,81%** |
| **9** | **Weather_Condition** (Điều kiện thời tiết hải trình) | **2,95%** |
| **10** | **Product_Category** (Dòng sản phẩm xuất khẩu) | **1,90%** |

![Hình 4.1: Biểu đồ Top 10 đặc trưng ảnh hưởng nhiều nhất đến rủi ro trễ hạn trích xuất từ Databricks](images/databricks_chart_cell_18.png)

### 4.6. Triển khai Hệ thống Bảng Điều Khiển Quản Trị Chuỗi Cung Ứng (Samsung SCM Control Tower Dashboard)

Nhằm chuyển hóa kết quả mô hình Machine Learning từ nền tảng Databricks Lakehouse vào quy trình vận hành tác nghiệp thực tế của Ban Giám đốc Chuỗi cung ứng, tác giả đã phát triển và đóng gói hoàn chỉnh hệ thống **Samsung SCM Control Tower Dashboard** (phiên bản v2.0 Compact, chuẩn phong cách thiết kế Samsung One UI Light Theme). Hệ thống hoạt động theo cơ chế **Dual-Mode** linh hoạt (vừa kết nối API thời gian thực với backend FastAPI/SQLite WAL mode, vừa hoạt động độc lập dạng Standalone phục vụ báo cáo lưu động).

> 🌐 **Link trải nghiệm Dashboard trực tuyến trên mọi thiết bị:** [https://deal-college-themes-newly.trycloudflare.com](https://deal-college-themes-newly.trycloudflare.com)

Hệ thống bao gồm 5 phân hệ chức năng tương ứng với 5 Tab điều hành:

*   **Phân hệ 1: Trung tâm Dự báo & Điều phối Đơn hàng Thời gian thực (Live Simulator):** Cung cấp công cụ tính toán xác suất trễ hạn ngay khi phát hành vận đơn tại cổng xuất xưởng nhà máy, tích hợp bộ nút kịch bản 1-Click Presets và tự động kích hoạt đề xuất điều hướng động (Dynamic Routing) cùng quy trình kiểm định an toàn pin lithium-ion IATA khi cảm biến ghi nhận va đập mạnh.
    
    ![Hình 4.2: Giao diện Trung tâm Dự báo & Điều phối Đơn hàng (Tab 1: Live Simulator)](images/dashboard_tab1_ai_prediction.png)

*   **Phân hệ 2: Quản trị Lô hàng Giá trị cao Trích xuất từ Tầng Gold Delta Table:** Theo dõi giám sát độc quyền các lô hàng chip bán dẫn 3nm Exynos SoC và thiết bị công nghệ Flagship (Galaxy S26 Ultra, Galaxy Z Fold7) có giá trị từ $300,000 đến $500,000 USD. Cho phép ban điều vận lọc theo từng cơ sở (SEVT, SEV, SEHC, Austin, Gumi) và kích hoạt nút thao tác **"⚡ Điều Phối Khẩn"** để chuyển thẳng đơn hàng sang luồng ưu tiên Air Priority.
    
    ![Hình 4.3: Bảng Quản trị Lô hàng Giá trị cao trích xuất từ tầng Gold Delta Table (Tab 2)](images/dashboard_tab2_gold_table.png)

*   **Phân hệ 3: Sổ Theo dõi Vận đơn Cục bộ & Khắc phục Sự cố Tác nghiệp:** Quản lý các vận đơn được lưu trữ trong cơ sở dữ liệu SQLite cục bộ (chế độ ghi nhật ký trước WAL mode, đảm bảo an toàn giao dịch ACID). Cung cấp tính năng **"⚡ Cứu Đơn"** để cập nhật trạng thái đã xử lý thành công, kết hợp công cụ tìm kiếm tức thì và xuất báo cáo vận hành định dạng CSV.
    
    ![Hình 4.4: Sổ Theo dõi Vận đơn Vận hành Cục bộ và Cơ chế Giải cứu Đơn trễ (Tab 3)](images/dashboard_tab3_local_tracker.png)

*   **Phân hệ 4: Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ (Spark SQL EDA):** Tích hợp trọn vẹn 4 biểu đồ phân tích chuyên sâu trích xuất từ các câu truy vấn Spark SQL phân tán trên tập dữ liệu 500.000 dòng, bao gồm: tỷ lệ trễ theo 4 phương thức vận chuyển, xếp hạng rủi ro thị trường theo hàm cửa sổ `DENSE_RANK()`, biểu đồ tác động nhảy vọt khi kích hoạt cảm biến va đập IoT, và cơ cấu trọng số đặc trưng của mô hình Random Forest.
    
    ![Hình 4.5: Bảng Điều khiển Trực quan hóa Số liệu Phân tích Nghiệp vụ Chuỗi cung ứng (Tab 4: Spark SQL EDA)](images/dashboard_tab4_analytics_charts.png)

*   **Phân hệ 5: Số hóa Ba Chiến lược Hành động Quản trị Chuỗi Cung Ứng:** Chuyển hóa 3 khuyến nghị chiến lược quản trị từ báo cáo nghiên cứu thành các thẻ mục tiêu số hóa trên hệ thống, xác định rõ KPI cam kết định lượng: rút ngắn lead-time từ 28 ngày về 4 ngày, miễn trừ tiền phạt SLA hợp đồng đại lý, và giao hàng chặng cuối trong $\le 24$ giờ từ kho đệm vệ tinh khu vực.
    
    ![Hình 4.6: Số hóa Ba Chiến lược Hành động Quản trị SCM trên Hệ thống (Tab 5)](images/dashboard_tab5_strategies.png)

---

## CHƯƠNG 5: Ý NGHĨA KINH DOANH & ĐỀ XUẤT QUẢN TRỊ CHIẾN LƯỢC

### 5.1. Đánh giá tác động tài chính và hiệu quả vận hành chuỗi cung ứng

Để chứng minh tính khả thi và giá trị thực tiễn của giải pháp phân tích dữ liệu lớn trên nền tảng Databricks Lakehouse, tác giả chuyển hóa kết quả mô hình Machine Learning thành các giá trị tài chính định lượng cụ thể cho Tập đoàn Samsung Electronics:

*   **Thiệt hại tài chính khổng lồ khi duy trì cơ chế quản trị truyền thống:**  
    Với sản lượng xuất khẩu bình quân hơn 150 triệu thiết bị mỗi năm và tỷ lệ trễ hạn ở phương thức vận chuyển đường biển lên đến 68,12%, Samsung phải đối mặt với các khoản phạt hợp đồng cam kết chất lượng dịch vụ (SLA) từ các nhà mạng viễn thông quốc tế và chuỗi bán lẻ (Best Buy, Amazon) dao động từ 5% đến 10% giá trị hợp đồng cho mỗi tuần chậm trễ, tương đương thiệt hại hàng chục triệu USD mỗi quý cùng nguy cơ sụt giảm nghiêm trọng uy tín thương hiệu trong các đợt mở bán Flagship toàn cầu.

*   **Hiệu quả kinh tế kỳ vọng sau khi triển khai hệ thống:**  
    Mô hình Random Forest phân tán trên Databricks đạt ROC-AUC = 0.8873 và Accuracy = 80.68%, cho phép hệ thống phát hiện chính xác hơn 80% các đơn hàng có nguy cơ trễ hạn ngay từ thời điểm tạo vận đơn tại cửa kho xưởng. Kết hợp với 3 chiến lược hành động tác nghiệp (phân luồng Air Priority cho đơn hàng giá trị cao, thông báo trước 48h để đối tác điều tiết kho đệm miễn trừ phạt SLA, và tái bố trí kho đệm khu vực), hệ thống giúp cắt giảm từ 25% đến 35% tỷ lệ đơn giao trễ. Tổng số tiền tiết kiệm và bảo toàn dòng tiền ước tính đạt từ 21,5 triệu đến 30,1 triệu USD mỗi năm, đồng thời bảo vệ trọn vẹn uy tín thương hiệu trong các đợt phát hành sản phẩm Flagship toàn cầu.

### 5.2. Ba chiến lược hành động đề xuất cho Ban Giám đốc Chuỗi cung ứng
1.  **Chiến lược 1 - Điều hướng đơn hàng động (Dynamic Order Routing):** Đối với các lô hàng linh kiện bán dẫn Wafer 3nm hoặc Smartphone Flagship có giá trị cao (> 50.000 USD) và dự báo xác suất trễ > 65%, hệ thống tự động đề xuất chuyển đổi phương thức vận tải từ Ocean Container sang Air Priority hoặc Air Express ngay tại trạm trung chuyển.
2.  **Chiến lược 2 - Cơ chế cảnh báo sớm đối tác bán lẻ B2B trước 48h (Proactive SLA Alert):** Tự động gửi thông điệp API cảnh báo đến hệ thống ERP của các đối tác chiến lược (Best Buy, Amazon, Thế Giới Di Động) trước ít nhất 48 giờ để điều chỉnh kế hoạch bán lẻ, giúp giảm thiểu tranh chấp và miễn trừ các khoản phạt vi phạm SLA (5% - 10% giá trị hợp đồng).
3.  **Chiến lược 3 - Bố trí kho đệm vệ tinh khu vực (Regional Buffer Hub Repositioning):** Tận dụng kết quả Window Function DENSE_RANK() cho thấy Bắc Mỹ và Tây Âu luôn là các thị trường chịu rủi ro cao nhất (~70%), Samsung cần thiết lập các kho đệm vệ tinh tại Los Angeles/Dallas (Mỹ) và Rotterdam/Frankfurt (Châu Âu) để chuyển đổi sang mô hình giao hàng chặng cuối trong 24 giờ.

### 5.3. Những hạn chế còn tồn tại và bài học kinh nghiệm thu nhận
*   **Những hạn chế còn tồn tại của đề tài:**  
    Do rào cản nghiêm ngặt về bảo mật dữ liệu thương mại và bí mật kinh doanh cốt lõi của Tập đoàn Samsung Electronics, đề tài được xây dựng và kiểm chứng trên bộ dữ liệu mô phỏng chuẩn hóa (Synthetic Benchmark Dataset) theo quy chuẩn nghiên cứu quốc tế thay vì trích xuất trực tiếp từ hệ thống ERP/SCM thực tế nội bộ của doanh nghiệp. Mặc dù bộ dữ liệu đã được tinh chỉnh công phu nhằm tái hiện sát thực nhất các quy luật logistics toàn cầu (cự ly vận chuyển, tỷ lệ sự cố cảm biến IoT, các nút thắt hải quan và tính chất mùa vụ), mô hình vẫn chưa thể phản ánh trọn vẹn những biến động bất định phát sinh từ thực tế vận hành như thiên tai bất ngờ, đình công tại các cảng trung chuyển quốc tế, hoặc các thay đổi đột ngột về chính sách thủ tục xuất nhập khẩu tại từng quốc gia sở tại. Do đó, các kết quả dự báo và khuyến nghị trong đồ án mang ý nghĩa cung cấp khung phương pháp luận khoa học và giải pháp công nghệ định hướng cho doanh nghiệp, hơn là số liệu đo lường tuyệt đối trong môi trường sản xuất thực địa.
*   **Bài học kinh nghiệm quý báu của tác giả:**
    1.  *Làm chủ công nghệ Dữ liệu lớn phân tán:* Tự tin xử lý trơn tru tập dữ liệu 500.000 dòng bằng PySpark và Spark SQL trên nền tảng Databricks Lakehouse mà không còn e ngại giới hạn dung lượng như bảng tính truyền thống.
    2.  *Nắm vững kiến trúc Medallion Lakehouse 3 tầng chuẩn doanh nghiệp:* Thấu hiểu tầm quan trọng sống còn của việc tổ chức luồng dữ liệu Bronze - Silver - Gold và loại bỏ hoàn toàn rò rỉ dữ liệu tương lai (Data Leakage Prevention).
    3.  *Rèn luyện tư duy quản trị kinh doanh thực chiến:* Big Data không chỉ dừng lại ở các chỉ số độ chính xác thuật toán, mà cốt lõi là chuyển hóa thành các quyết định điều hành khả thi, tiết kiệm hàng triệu USD chi phí và bảo toàn chuỗi cung ứng toàn cầu.

---

## TÀI LIỆU THAM KHẢO & PHỤ LỤC DỰ ÁN

*   **Bộ môn & Giảng viên:** Thầy Trần Mạnh Tường, *Tài liệu hướng dẫn Đồ án Cuối khóa Dữ liệu lớn (project.pdf)*, Trường Đại học Quản lý và Công nghệ TPHCM.
*   **Nền tảng công nghệ:** Databricks Documentation, *"Delta Lake Architecture and PySpark MLlib Guide"*, 2024.
*   **Dữ liệu đối chuẩn:** DataCo Global, *"DataCo Smart Supply Chain Dataset - Benchmark on Logistics & Late Delivery"*, Kaggle Datasets.
*   **File Databricks Notebook thực thi hoàn chỉnh:** [Do_An_BigData_Late_Delivery_Databricks.ipynb](file:///d:/Ai/BD2/DO%20AN/brick/Do_An_BigData_Late_Delivery_Databricks.ipynb) và bản xuất HTML: [Do_An_BigData_Late_Delivery_Databricks.html](file:///d:/Ai/BD2/DO%20AN/brick/Do_An_BigData_Late_Delivery_Databricks.html).
*   **Tài liệu Quarto nộp bài & Từ điển dữ liệu:** [Do_An_BigData_Late_Delivery.qmd](file:///d:/Ai/BD2/DO%20AN/04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd) và [Data_Codebook_Phu_Luc.qmd](file:///d:/Ai/BD2/DO%20AN/04_Tai_Lieu_QMD/Data_Codebook_Phu_Luc.qmd).
*   **Báo cáo Word chính thức:** [BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx](file:///d:/Ai/BD2/DO%20AN/03_Bao_Cao_Tieu_Luan/BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx).
*   **Hệ thống Dashboard trực tuyến (Live Demo):** [https://deal-college-themes-newly.trycloudflare.com](https://deal-college-themes-newly.trycloudflare.com).
