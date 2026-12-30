# BÁO CÁO TỰ HỌC & BÀI LÀM Ở NHÀ — BUỔI 23
**Chủ đề:** Hệ thống Business Intelligence & Thiết kế Dashboard quản trị với Power BI  
**Học phần:** Big Data Modeling and AI  
**Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
**Mã số sinh viên (MSSV):** 2403700115  
**Trường:** Đại học Quản lý và Công nghệ TPHCM (UMT)  

---

# PHẦN 1: CÂU TRẢ LỜI 5 CÂU HỎI TỰ KIỂM TRA (PHẦN 6)

### Câu 1: (R/U) Nêu và giải thích ngắn gọn vai trò của 5 khối chức năng cấu thành (Building Blocks) trong hệ thống Microsoft Power BI: Visualizations, Datasets, Reports, Dashboards và Tiles.

**Thưa Thầy, em xin giải thích vai trò của 5 khối chức năng cơ bản này như sau:**

1. **Visualizations (Hình ảnh trực quan):**
   - Là từng biểu đồ đơn lẻ (như biểu đồ cột, biểu đồ đường, biểu đồ tròn, thẻ KPI hoặc bản đồ) được tạo ra để trực quan hóa một chỉ số hay một khía cạnh phân tích cụ thể từ dữ liệu.
2. **Datasets / Semantic Models (Mô hình tập dữ liệu):**
   - Là tập hợp các bảng dữ liệu đã được làm sạch, thiết lập mối quan hệ với nhau (Data Modeling) và tích hợp các công thức tính toán DAX. Đây chính là nền móng dữ liệu trung tâm nuôi sống toàn bộ các báo cáo bên trên.
3. **Reports (Báo cáo tương tác đa trang):**
   - Là một tập hợp gồm một hoặc nhiều trang báo cáo chứa các Visualizations được sắp xếp có chủ đích xung quanh một chủ đề quản trị (ví dụ: Báo cáo Bán hàng, Báo cáo Chi phí). Báo cáo cho phép người dùng nhấp chuột tương tác lọc chéo hoặc đào sâu (drill-down) dữ liệu rất linh hoạt.
4. **Dashboards (Bảng điều khiển quản trị một trang):**
   - Là một trang tổng quan cấp cao được tạo và chia sẻ trên dịch vụ đám mây Power BI Service. Dashboard gom các chỉ số KPI quan trọng nhất được ghim (pinned) từ nhiều Reports khác nhau lại vào đúng **một màn hình duy nhất** giúp các nhà quản lý nắm bắt tình hình hoạt động của công ty trong tích tắc.
5. **Tiles (Ô thẻ thành phần):**
   - Là từng ô vuông hoặc khối hình chữ nhật xuất hiện trên Dashboard. Mỗi Tile đại diện cho một biểu đồ đơn lẻ được ghim từ Report sang, hoặc là một hình ảnh, đoạn chữ ghi chú được đính kèm vào Dashboard.

---

### Câu 2: (R/U) Phân biệt điểm khác nhau cơ bản giữa Power BI Desktop (bản cài đặt trên máy) và Power BI Service (bản đám mây trên web). Chức năng nào chỉ có thể thực hiện trên Desktop, và chức năng nào chỉ có thể thực hiện trên Service?

**Thưa Thầy, em xin phân biệt hai môi trường làm việc này như sau:**

* **Phân biệt bản chất:**
  - **Power BI Desktop:** Là phần mềm cài đặt trực tiếp trên máy tính Windows cá nhân, đóng vai trò là **công cụ thiết kế và xây dựng mô hình chính** (Authoring Tool).
  - **Power BI Service:** Là nền tảng đám mây chạy trên trình duyệt web của Microsoft, đóng vai trò là **nơi xuất bản, phân phối báo cáo và chia sẻ cộng tác** (Distribution & Collaboration Platform).

* **Các chức năng độc quyền trên từng nền tảng:**
  - **Chỉ có thể thực hiện trên Power BI Desktop:**
    1. *Mô hình hóa dữ liệu chuyên sâu (Data Modeling):* Tạo mối quan hệ giữa các bảng dữ liệu (Relationships 1-n, n-n) và thiết kế mô hình dữ liệu Star Schema.
    2. *Biến đổi dữ liệu với Power Query nâng cao:* Chỉnh sửa, kết hợp, gộp bảng và viết các câu lệnh biến đổi dữ liệu thô bằng ngôn ngữ M-Code.
    3. *Soạn thảo các cột tính toán và bảng tính toán DAX phức tạp.*
  - **Chỉ có thể thực hiện trên Power BI Service:**
    1. *Tạo và ghim các Dashboard 1 trang:* Gom các Tiles từ nhiều báo cáo khác nhau vào chung một màn hình tổng thể.
    2. *Cài đặt lịch cập nhật dữ liệu tự động (Scheduled Refresh)* thông qua On-premises Data Gateway.
    3. *Quản lý phân quyền và chia sẻ:* Cấp quyền xem cho từng phòng ban (Workspace access), chia sẻ qua Microsoft Teams và cài đặt chuông cảnh báo dữ liệu tự động (Data Alerts) gửi về điện thoại khi doanh số bị sụt giảm.

---

### Câu 3: (Ap) Một cửa hàng bán lẻ có bảng dữ liệu `DonHang` gồm 100.000 dòng. Bạn muốn tính chỉ số: *Giá trị đơn hàng trung bình (Average Order Value - AOV)*. Hãy viết công thức DAX dạng Measure để tính chỉ số này dựa trên tổng doanh thu và tổng số lượng đơn hàng duy nhất.

**Thưa Thầy, em xin viết công thức DAX tính AOV an toàn với hàm DIVIDE như sau:**

```dax
AOV = 
VAR TongDoanhThu = SUM(DonHang[DoanhThu])
VAR TongSoDonHang = DISTINCTCOUNT(DonHang[MaDonHang])
RETURN
    DIVIDE(TongDoanhThu, TongSoDonHang, 0)
```

* **Giải thích công thức:**
  - `SUM(DonHang[DoanhThu])`: Tính tổng doanh số bán hàng của tất cả các dòng sản phẩm trong bảng.
  - `DISTINCTCOUNT(DonHang[MaDonHang])`: Đếm số lượng mã đơn hàng duy nhất (để tránh bị đếm trùng khi một đơn hàng có nhiều món đồ khác nhau).
  - `DIVIDE(TongDoanhThu, TongSoDonHang, 0)`: Phép chia an toàn trong Power BI. Nếu tập dữ liệu không có đơn hàng nào (`TongSoDonHang = 0`), hàm sẽ tự động trả về giá trị `0` thay vì báo lỗi chia cho 0 (`#DIV/0!`), giúp giao diện báo cáo luôn sạch đẹp và ổn định.

---

### Câu 4: (Ap) Trình bày các bước thiết lập một bộ lọc tương tác chéo (Cross-filtering) trên Power BI Report để khi người dùng nhấp chuột vào cột "Khu vực miền Bắc" trên biểu đồ cột thì biểu đồ tròn cơ cấu ngành hàng tự động lọc số liệu tương ứng của riêng miền Bắc.

**Thưa Thầy, em xin trình bày 4 bước thao tác trên Power BI Desktop như sau:**

- **Bước 1 (Chọn đối tượng phát tín hiệu lọc):** Nhấp chuột chọn vào biểu đồ cột doanh số theo khu vực.
- **Bước 2 (Bật chế độ chỉnh sửa tương tác):** Trên thanh công cụ Ribbon phía trên màn hình, chọn thẻ **Format (Định dạng)** $\to$ nhấp vào nút **Edit Interactions (Chỉnh sửa tương tác)**.
- **Bước 3 (Chọn chế độ lọc trên biểu đồ đích):** Nhìn sang góc trên bên phải của biểu đồ tròn cơ cấu ngành hàng, ta sẽ thấy xuất hiện 3 biểu tượng nhỏ:
  + Biểu tượng cái Phễu (**Filter** - Lọc thu gọn số liệu).
  + Biểu tượng cột màu đậm (**Highlight** - Làm nổi bật phần tử).
  + Biểu tượng vòng tròn gạch chéo (**None** - Không tương tác).  
  $\to$ Chúng ta nhấp chọn vào **Biểu tượng cái Phễu (Filter)**.
- **Bước 4 (Lưu thiết lập):** Nhấp lại vào nút **Edit Interactions** trên thanh Ribbon một lần nữa để khóa và ẩn thanh điều khiển tương tác. Lúc này, mỗi khi người dùng nhấp vào cột "Khu vực miền Bắc", biểu đồ tròn sẽ tự động cập nhật và chỉ hiển thị đúng tỷ trọng các ngành hàng bán ra tại riêng khu vực miền Bắc.

---

### Câu 5: (An/Ev) Dưới góc độ quản trị doanh nghiệp, hãy phân tích sự đánh đổi (trade-off) giữa hai chế độ nạp dữ liệu: **Import Mode** (tải toàn bộ dữ liệu vào bộ nhớ nén VertiPaq) và **DirectQuery** (truy vấn trực tiếp về cơ sở dữ liệu gốc Big Data mỗi khi tương tác). Khi nào thì một giám đốc công nghệ bắt buộc phải từ bỏ tốc độ vượt trội của Import Mode để chuyển sang DirectQuery?

**Thưa Thầy, em xin phân tích sự đánh đổi giữa hai chế độ này như sau:**

* **Về tốc độ tương tác và trải nghiệm người dùng:**
  - **Import Mode:** Tải toàn bộ dữ liệu vào bộ nhớ RAM của máy chủ thông qua công nghệ nén VertiPaq. Nhờ đó, mọi thao tác nhấp chuột, lọc chéo hay đổi góc nhìn đều phản hồi gần như tức thì (dưới 1 giây). Tuy nhiên, dữ liệu trong báo cáo chỉ là dữ liệu tĩnh tính đến lần làm mới gần nhất (Scheduled Refresh).
  - **DirectQuery:** Không lưu trữ dữ liệu bên trong Power BI. Mỗi lần người dùng nhấp chuột, Power BI sẽ dịch thao tác đó thành một câu lệnh SQL và gửi thẳng về máy chủ cơ sở dữ liệu gốc. Do đó, tốc độ hiển thị phụ thuộc hoàn toàn vào độ mạnh yếu của máy chủ cơ sở dữ liệu (có thể mất từ 5 đến 15 giây nếu máy chủ đang bận). Bù lại, người dùng luôn nhìn thấy dữ liệu mới nhất ở thời điểm hiện tại.

* **Trường hợp Giám đốc Công nghệ (CTO) bắt buộc phải chuyển sang DirectQuery:**
  1. **Quy mô dữ liệu quá khổng lồ (vượt ngưỡng RAM):** Khi tập dữ liệu giao dịch lên tới hàng chục tỷ dòng hoặc hàng chục Terabyte, việc tải toàn bộ vào RAM của Import Mode sẽ vượt quá hạn mức cho phép của gói Power BI (vượt trần dung lượng dataset).
  2. **Yêu cầu giám sát theo thời gian thực khắt khe (Real-time Monitoring):** Trong các nghiệp vụ đòi hỏi phản ứng từng giây như: theo dõi đơn hàng trong ngày hội Siêu Sale 11/11, giám sát hệ thống cảnh báo gian lận ngân hàng hoặc điều độ lưới điện, doanh nghiệp không thể chờ đợi chu kỳ cập nhật dữ liệu theo giờ của Import Mode mà bắt buộc phải dùng DirectQuery để nắm bắt biến động tức thời.
  3. **Yêu cầu tuân thủ an toàn dữ liệu nghiêm ngặt:** Nhiều tổ chức tài chính có quy định không được phép nhân bản hay lưu trữ bản sao dữ liệu nhạy cảm ra ngoài hệ thống máy chủ nội bộ. Lúc này DirectQuery là giải pháp duy nhất giúp dữ liệu luôn nằm yên tại chỗ trong kho lưu trữ của công ty.

---

# PHẦN 2: BÁO CÁO KẾT QUẢ THỰC HÀNH VỚI AI (PROMPT 1 & PROMPT 2)

### 1. Báo cáo Prompt 1: Viết 5 công thức DAX đo lường các chỉ số KPI bán lẻ

Em đã thực hành viết 5 công thức DAX theo đúng quy chuẩn sử dụng biến (VAR...RETURN) để tính toán các chỉ số kinh doanh chính:

#### 1. Tổng doanh thu (Total Revenue):
```dax
Total Revenue = SUM(DonHang[DoanhThu])
```

#### 2. Tỷ suất lợi nhuận ròng (Net Profit Margin %):
```dax
Net Profit Margin % = 
VAR TongLoiNhuan = SUM(DonHang[LoiNhuan])
VAR TongDoanhThu = [Total Revenue]
RETURN
    DIVIDE(TongLoiNhuan, TongDoanhThu, 0)
```

#### 3. Doanh thu lũy kế từ đầu năm đến nay (Year-to-Date Revenue):
```dax
Revenue YTD = 
TOTALYTD(
    [Total Revenue], 
    'BangLich'[Ngay]
)
```

#### 4. Tốc độ tăng trưởng doanh số so với cùng kỳ năm ngoái (YoY Growth %):
```dax
Revenue YoY % = 
VAR DoanhThuHienTai = [Total Revenue]
VAR DoanhThuNamNgoai = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('BangLich'[Ngay]))
RETURN
    DIVIDE(DoanhThuHienTai - DoanhThuNamNgoai, DoanhThuNamNgoai, 0)
```

#### 5. Số lượng khách hàng mua sắm tích cực trong kỳ (Active Customers):
```dax
Active Customers = DISTINCTCOUNT(DonHang[MaKhachHang])
```

---

### 2. Báo cáo Prompt 2: Thiết kế bố cục Dashboard Điều hành Bán lẻ (Executive Dashboard)

Để giúp ban lãnh đạo có thể nắm bắt được bức tranh kinh doanh toàn diện trong vòng 30 giây, em xin thiết kế bố cục Dashboard theo nguyên tắc 3 tầng thị giác:

```text
+----------------------------------------------------------------------------------------------------+
| FASTFASHION VIỆT NAM — BẢNG ĐIỀU HÀNH KINH DOANH QUÝ 4/2025               [BỘ LỌC KỲ] [BỘ LỌC KÊNH]|
+----------------------------------------------------------------------------------------------------+
|  TẦNG 1: DÃY THẺ KPI TỔNG QUAN (CARDS)                                                              |
|  [ TỔNG DOANH THU ]     [ TĂNG TRƯỞNG YOY ]     [ TỶ SUẤT LỢI NHUẬN ]     [ GIÁ TRỊ ĐƠN AOV ]      |
|      145.8 TỶ                 +18.5%                     22.4%                 580,000 Đ           |
+----------------------------------------------------------------------------------------------------+
|  TẦNG 2: XU HƯỚNG VÀ CƠ CẤU DOANH THU TRỌNG TÂM                                                    |
|  +---------------------------------------------+ +------------------------------------------------+|
|  | BIỂU ĐỒ ĐƯỜNG (LINE CHART):                  | | BIỂU ĐỒ THANH NGANG (BAR CHART):               ||
|  | Theo dõi Doanh số Thực tế so với Kế hoạch   | | Top 5 Nhóm Ngành Hàng Đóng Góp Doanh Số Cao     ||
|  | theo từng tháng trong năm 2025              | | (Thời trang Nữ > Đồ công sở > Giày dép...)     ||
|  +---------------------------------------------+ +------------------------------------------------+|
+----------------------------------------------------------------------------------------------------+
|  TẦNG 3: ĐỊA BÀN PHÂN BỔ VÀ CHI TIẾT CHI NHÁNH                                                      |
|  +---------------------------------------------+ +------------------------------------------------+|
|  | BẢN ĐỒ NHIỆT ĐỊA LÝ (FILLED MAP):            | | BẢNG MA TRẬN CHI TIẾT CHI NHÁNH:               ||
|  | Phân bổ doanh số theo các Tỉnh/Thành Việt Nam| | Tỷ lệ hoàn thành chỉ tiêu của từng cửa hàng    ||
|  | (Hà Nội, TP.HCM, Đà Nẵng là các vùng trọng tâm)| kèm thanh hiển thị mức độ tiến độ trực quan  ||
|  +---------------------------------------------+ +------------------------------------------------+|
+----------------------------------------------------------------------------------------------------+
```

* **Hai bộ lọc cắt (Slicers) quan trọng nhất:**
  1. **Slicer Thời gian (Date Range):** Giúp xem nhanh theo Ngày, Tuần, Tháng này, Quý này hoặc tùy chọn mốc ngày cụ thể.
  2. **Slicer Kênh bán hàng (Channel):** Cho phép lọc nhanh giữa: Kênh Cửa hàng trực tiếp, Kênh Sàn thương mại điện tử (Shopee/TikTok Shop) và Kênh Bán buôn.

---

# PHẦN 3: BẢN PHÁC THẢO BỐ CỤC 1 TRANG EXECUTIVE DASHBOARD BÁN LẺ THỜI TRANG

### 1. Bối cảnh bài toán kinh doanh tự chọn:
- Em lựa chọn đề tài: **Dashboard Quản trị Chuỗi Bán lẻ Thời trang "FastFashion Việt Nam"** với quy mô 85 cửa hàng trên cả nước và 3 gian hàng chính hãng trên sàn thương mại điện tử.
- Mục tiêu của trang Dashboard: Giúp Giám đốc Khối Kinh doanh (CCO) mỗi buổi sáng chỉ cần nhìn qua một màn hình là biết được ngay cửa hàng nào đang hụt doanh thu và dòng sản phẩm nào đang bán chạy nhất.

### 2. Thiết kế chi tiết các khối trên màn hình:
- **Khu vực đầu trang (Header):** Đặt logo thương hiệu, tên Dashboard và dòng chữ cập nhật giờ tự động: `Dữ liệu làm mới lúc 06:00 sáng nay`.
- **Hàng thẻ số phía trên (KPI Cards):** Đặt 4 chỉ số sinh mệnh của chuỗi bán lẻ: Doanh số tổng (145.8 tỷ), Tốc độ tăng trưởng so với năm ngoái (+18.5%), Tỷ suất lợi nhuận gộp (22.4%), và Giá trị trung bình một đơn hàng (580,000 đồng).
- **Khu vực đồ thị bên trái:** Đặt biểu đồ kết hợp (Line and Column Chart) theo dõi Doanh thu thực tế từng tuần so với Chỉ tiêu giao cho đội ngũ bán hàng.
- **Khu vực đồ thị bên phải:** Đặt biểu đồ Treemap thể hiện cơ cấu doanh thu theo từng danh mục quần áo (Đầm váy dạ hội, Áo sơ mi nam, Quần Tây, Phụ kiện), nhấp vào ô nào sẽ tự động lọc dữ liệu của ô đó trên toàn bộ trang.
- **Khu vực phía dưới cùng:** Đặt bảng ma trận liệt kê 10 chi nhánh cửa hàng có doanh thu cao nhất và 5 chi nhánh đang bị hụt chỉ tiêu sâu nhất để kịp thời có chính sách điều chuyển nhân sự và hàng hóa.
