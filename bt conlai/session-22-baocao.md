# BÁO CÁO TỰ HỌC & BÀI LÀM Ở NHÀ — BUỔI 22
**Chủ đề:** Nền tảng trực quan hóa dữ liệu kinh doanh & Giao diện phân tích Big Data (Apache Hue & Jupyter Notebook)  
**Học phần:** Big Data Modeling and AI  
**Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
**Mã số sinh viên (MSSV):** 2403700115  
**Trường:** Đại học Quản lý và Công nghệ TPHCM (UMT)  

---

# PHẦN 1: CÂU TRẢ LỜI 5 CÂU HỎI TỰ KIỂM TRA (PHẦN 6)

### Câu 1: (R/U) Giải thích nguyên tắc cốt lõi: *"Form follows Function"* (Hình thức phục vụ Chức năng) trong trực quan hóa dữ liệu kinh doanh. Đưa ra 1 ví dụ về một biểu đồ có hình thức cầu kỳ nhưng làm suy giảm chức năng truyền đạt thông tin.

**Thưa Thầy, em xin trình bày cách hiểu của mình về nguyên tắc này như sau:**

* **Giải thích nguyên tắc *"Form follows Function"*:**
  - Trong trực quan hóa dữ liệu, **Chức năng (Function)** luôn phải là ưu tiên số một: đó là việc truyền tải thông tin chính xác, nhanh chóng và giúp người quản lý nhìn vào là có thể đưa ra được quyết định ngay mà không bị hiểu lầm.
  - **Hình thức (Form)** (màu sắc, hiệu ứng, loại biểu đồ) chỉ là công cụ để phục vụ cho chức năng đó. Một biểu đồ được đánh giá là xuất sắc không nằm ở chỗ vẽ có lung linh, cầu kỳ hay không, mà là ở chỗ nó có giúp người xem nắm bắt được bản chất câu chuyện của dữ liệu một cách nhẹ nhàng nhất hay không.

* **Ví dụ về biểu đồ cầu kỳ nhưng phản tác dụng:**
  - **Biểu đồ tròn 3D nghiêng góc (3D Pie Chart):**
    + *Hình thức:* Nhìn qua có vẻ rất hiện đại và bắt mắt trên slide thuyết trình.
    + *Suy giảm chức năng:* Do hiệu ứng 3D và góc nghiêng phối cảnh, phần lát cắt nằm ở phía trước mắt người xem bị phóng to giả tạo, khiến cho một lát cắt chỉ chiếm 20% nhìn lại có vẻ to hơn cả lát cắt 35% nằm ở phía góc xa. Ngoài ra, mắt người vốn dĩ rất khó so sánh độ chênh lệch giữa các góc quạt hình tròn, nên việc thêm hiệu ứng 3D chỉ làm thông tin bị bóp méo thêm và gây khó khăn cho người đọc.

---

### Câu 2: (R/U) Phân biệt vai trò của Apache Hue và Apache Hive trong hệ sinh thái Hadoop. Tại sao nói Hue không phải là nơi lưu trữ hay xử lý dữ liệu mà chỉ là tầng giao diện (Presentation Layer)?

**Thưa Thầy, em xin phân biệt hai thành phần này như sau:**

* **Phân biệt vai trò:**
  - **Apache Hive:** Đóng vai trò là một **Kho dữ liệu phân tán (Data Warehouse)**. Hive chịu trách nhiệm tiếp nhận câu truy vấn dạng HiveQL (tương tự SQL), sau đó dịch câu lệnh đó thành các tác vụ tính toán song song (như MapReduce, Tez hoặc Spark) để trực tiếp quét và xử lý dữ liệu đang nằm trên hệ thống lưu trữ phân tán HDFS.
  - **Apache Hue:** Đóng vai trò là một **Giao diện web dành cho người dùng (Web GUI / Client)**. Hue cung cấp khung soạn thảo truy vấn thân thiện, hỗ trợ tự động gợi ý cú pháp, xem trước danh sách bảng và vẽ nhanh các đồ thị đơn giản.

* **Tại sao nói Hue chỉ là tầng giao diện (Presentation Layer):**
  - Hue hoàn toàn **không lưu trữ** bất kỳ tệp dữ liệu lớn nào của công ty (dữ liệu nằm trên ổ đĩa phân tán HDFS).
  - Hue cũng **không trực tiếp chạy các phép toán xử lý**. Khi chúng ta nhấn nút thực thi truy vấn trên màn hình Hue, Hue chỉ làm nhiệm vụ gửi chuỗi lệnh đó về cho Hive Server hoặc Impala phía dưới xử lý. Khi nào máy chủ tính toán xong, Hue chỉ việc nhận dữ liệu kết quả và hiển thị lên trình duyệt web cho người dùng xem.

---

### Câu 3: (Ap) Doanh nghiệp có tập dữ liệu gồm 12 tháng kinh doanh năm 2025 với 3 trường dữ liệu: `Tháng`, `Doanh số kế hoạch`, và `Doanh số thực tế`. Hãy đề xuất cách lựa chọn và kết hợp biểu đồ tối ưu nhất để người xem nhìn thấy ngay tháng nào vượt chỉ tiêu, tháng nào hụt chỉ tiêu.

**Thưa Thầy, để phục vụ nhu cầu so sánh nhanh chóng cho ban giám đốc, em xin đề xuất 2 giải pháp tối ưu:**

* **Phương án tối ưu nhất: Dùng Biểu đồ đạn (Bullet Chart / Target Bar Chart)**
  - *Cách thiết kế:* Với mỗi tháng, chúng ta vẽ một cột màu xanh thể hiện **Doanh số thực tế**, và đặt một vạch kẻ ngang đậm (hoặc vạch màu đỏ) biểu thị **Doanh số kế hoạch**.
  - *Hiệu quả:* Người xem chỉ cần lướt mắt qua trong 2 giây là nhận ra ngay: những tháng nào cột xanh vượt qua vạch kẻ là **đạt/vượt kế hoạch**, còn tháng nào cột xanh nằm thụt lùi dưới vạch kẻ là **bị hụt chỉ tiêu**.

* **Phương án kết hợp: Dùng Biểu đồ chênh lệch (Variance Column Chart)**
  - Thay vì vẽ cả hai con số, ta vẽ trực tiếp cột chênh lệch ($\Delta = \text{Thực tế} - \text{Kế hoạch}$):
    + Cột nhô lên trên trục 0 tô màu **Xanh lá**: Thể hiện số tiền vượt kế hoạch (+).
    + Cột rớt xuống dưới trục 0 tô màu **Đỏ**: Thể hiện số tiền bị thiếu hụt (-).
  - Cách thể hiện này giúp người lãnh đạo không cần phải tự làm phép tính trừ nhẩm trong đầu mà nhìn thấy ngay quy mô chênh lệch của từng tháng.

---

### Câu 4: (Ap) Trong Jupyter Notebook, hãy viết cấu trúc định dạng Markdown chuẩn để tạo một bảng tóm tắt 3 cột: `Tên công cụ`, `Nhóm người dùng chính`, `Ưu điểm nổi bật` so sánh giữa Apache Hue và Jupyter Notebook.

**Thưa Thầy, em xin viết mã nguồn Markdown cho bảng so sánh như sau:**

```markdown
| Tên công cụ | Nhóm người dùng chính | Ưu điểm nổi bật |
| :--- | :--- | :--- |
| **Apache Hue** | Chuyên viên phân tích nghiệp vụ (BA), Phân tích dữ liệu (DA), Quản trị viên hệ thống | Hoạt động trực tiếp trên nền web không cần cài đặt; giao diện trực quan giúp soạn thảo truy vấn SQL/HiveQL nhanh với tính năng gợi ý schema bảng và chia sẻ câu lệnh nội bộ trên cụm Big Data Hadoop. |
| **Jupyter Notebook** | Kỹ sư khoa học dữ liệu (Data Scientist), Lập trình viên Machine Learning, Nhà nghiên cứu | Hỗ trợ lập trình tương tác đa ngôn ngữ (Python, R, PySpark); kết hợp linh hoạt giữa các đoạn code thực thi, biểu đồ đồ họa phân tích và các khối văn bản ghi chú Markdown có công thức toán học. |
```

---

### Câu 5: (An/Ev) Tại sao việc trục tung không bắt đầu từ số 0 (Zero-baseline) lại là điều cấm kỵ đối với Biểu đồ cột (Bar Chart) nhưng lại hoàn toàn được chấp nhận đối với Biểu đồ đường (Line Chart) theo dõi biến động giá vàng hoặc chỉ số chứng khoán VN-Index? Phân tích bản chất khác nhau về cách não bộ con người giải mã thông điệp thị giác từ hai loại biểu đồ này.

**Thưa Thầy, em nhận thấy điều này xuất phát từ bản chất cơ chế tiếp nhận thị giác của mắt và não bộ người xem đối với từng hình dạng hình học:**

1. **Đối với Biểu đồ cột (Bar Chart): Não bộ đo lường thông qua CHIỀU DÀI và DIỆN TÍCH (Length & Area).**
   - Khi quan sát một cây cột, tiềm thức của chúng ta tự động so sánh chiều dài từ chân cột (vạch 0) lên tới đỉnh cột.
   - Nếu chúng ta cắt cụt trục tung (ví dụ: bắt đầu từ số 95 thay vì từ 0), thì một cột mang giá trị 100 sẽ có chiều dài hiển thị là $5$, trong khi một cột mang giá trị 96 chỉ có chiều dài hiển thị là $1$. Kết quả là mắt người nhìn vào sẽ cảm thấy cột 100 **dài gấp 5 lần** cột 96, trong khi thực tế hai số này chỉ chênh lệch nhau có $4\%$. Điều này tạo ra sự hiểu lầm và ngụy tạo số liệu thị giác rất tai hại. Vì vậy, **Biểu đồ cột bắt buộc phải có trục tung bắt đầu từ số 0**.

2. **Đối với Biểu đồ đường (Line Chart): Não bộ đo lường thông qua VỊ TRÍ, ĐỘ DỐC và XU HƯỚNG (Position & Slope).**
   - Khi nhìn vào một đường cong xu hướng, mắt người không đi đo diện tích phía dưới đáy mà tập trung theo dõi sự thay đổi về độ dốc lên/xuống và nhịp dao động giữa các mốc thời gian.
   - Các chỉ số như giá vàng (quanh mức 80 – 85 triệu đồng/lượng) hay chỉ số chứng khoán VN-Index (quanh mức 1,200 – 1,280 điểm) thường chỉ biến động nhẹ từ 0.5% đến 2% mỗi ngày. Nếu chúng ta bắt buộc trục tung phải bắt đầu từ số 0, thì toàn bộ đường biến động giá sẽ biến thành một **đường thẳng tắp nằm ngang ở tít trên đỉnh đồ thị**, khiến nhà đầu tư hoàn toàn không thể quan sát được các bước đảo chiều, độ rung lắc hay xu hướng ngắn hạn của thị trường. Do đó, việc thu hẹp trục tung trên Biểu đồ đường là hoàn toàn hợp lý và đúng chuẩn kỹ thuật phân tích.

---

# PHẦN 2: BÁO CÁO KẾT QUẢ THỰC HÀNH VỚI AI (PROMPT 1 & PROMPT 3)

### 1. Báo cáo Prompt 1: Chọn đúng dạng biểu đồ cho 5 bài toán kinh doanh bán lẻ đa kênh

Em đã thảo luận và lập bảng đối chiếu lựa chọn biểu đồ phù hợp theo đúng nguyên tắc *Hình thức phục vụ Chức năng*:

| STT | Bài toán phân tích kinh doanh | Dạng biểu đồ tối ưu | Các trục hiển thị | Lý do lựa chọn (Form follows Function) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | So sánh doanh thu quý 3 giữa 10 chi nhánh cửa hàng | **Biểu đồ thanh nằm ngang (Horizontal Bar Chart)** sắp xếp giảm dần | - Trục tung (Y): Tên chi nhánh<br>- Trục hoành (X): Doanh số (tỷ đồng) | Tên các chi nhánh thường dài; hiển thị theo dạng thanh ngang giúp nhãn chữ dễ đọc, không bị nghiêng vẹo; sắp xếp từ cao xuống thấp giúp nhận diện ngay chi nhánh bán chạy nhất và chi nhánh đang yếu kém. |
| **2** | Theo dõi tốc độ tăng trưởng doanh số hàng ngày trong tháng khuyến mãi | **Biểu đồ đường (Line Chart)** | - Trục hoành (X): Ngày trong tháng (1 đến 30)<br>- Trục tung (Y): Doanh số ngày | Biểu đồ đường là lựa chọn chuẩn mực nhất để phản ánh dữ liệu chuỗi thời gian liên tục, giúp thấy rõ các đỉnh sóng bùng nổ doanh thu vào các ngày chạy quảng cáo. |
| **3** | Cơ cấu đóng góp của 4 kênh bán lẻ (Cửa hàng, Shopee, TikTok Shop, Web) | **Biểu đồ Donut (Donut Chart)** | - Các lát cắt: 4 kênh bán lẻ<br>- Giá trị: Tỷ lệ phần trăm (%) | Số lượng kênh ít (dưới 5 mục); hình dáng Donut gọn gàng, khoảng trống ở giữa có thể ghi tổng doanh thu, thể hiện tốt tỷ trọng đóng góp của từng kênh. |
| **4** | Mối tương quan giữa Chi phí quảng cáo và Lượt khách đến cửa hàng | **Biểu đồ phân tán (Scatter Plot)** | - Trục X: Chi phí quảng cáo (triệu)<br>- Trục Y: Lượt khách ghé thăm | Giúp phát hiện nhanh mối quan hệ đồng biến, nghịch biến hoặc nhận diện các điểm bất thường (như những ngày chi rất nhiều tiền quảng cáo nhưng lượt khách ghé lại rất thấp). |
| **5** | Phân bổ số lượng đơn hàng theo các khung giờ trong ngày (8h - 22h) | **Biểu đồ cột dọc (Column Chart)** | - Trục hoành (X): Khung giờ trong ngày<br>- Trục tung (Y): Số lượng đơn | Giúp người quản trị nhận diện rõ khung giờ cao điểm (Peak Hours) để bố trí nhân viên trực ca và hỗ trợ bên vận chuyển lấy hàng kịp thời. |

---

### 2. Báo cáo Prompt 3: Nhận xét phản biện về các biểu đồ ngụy tạo dữ liệu trong slide của phòng Marketing

Đóng vai trò là Giám đốc Điều hành (CEO) khi nhận được slide trình bày có hai biểu đồ vi phạm nguyên tắc trực quan hóa dữ liệu, em xin soạn thảo văn bản góp ý như sau:

> **Kính gửi:** Trưởng phòng Marketing & Đội ngũ chuẩn bị Báo cáo  
> **Chủ đề:** Yêu cầu rà soát và chỉnh sửa lại hai biểu đồ chưa chuẩn xác về mặt thị giác trong bản thảo Báo cáo Kinh doanh
> 
> "Chào anh/chị, tôi vừa xem qua bản thảo slide trình chiếu của phòng Marketing và nhận thấy có hai biểu đồ cần phải chỉnh sửa lại ngay để đảm bảo tính khách quan và tính trung thực của số liệu:
> 
> 1. **Về Biểu đồ cột so sánh Doanh thu (Trang 12):**
>    - Việc cắt ngắn trục tung để biểu đồ bắt đầu từ 98 tỷ đồng nhằm làm cho cột 105 tỷ của công ty ta trông cao gấp 3 lần cột 100 tỷ của đối thủ là cách trình bày thiếu minh bạch. Mức chênh lệch thực tế chỉ là 5%, nhưng biểu đồ lại tạo cảm giác chúng ta đang bỏ xa đối thủ một khoảng rất lớn. Nếu đối tác hoặc khách hàng phát hiện ra, hình ảnh chuyên nghiệp và sự uy tín của công ty sẽ bị ảnh hưởng.
>    - **Hướng điều chỉnh:** Đưa trục tung về đúng **mốc bắt đầu từ số 0**. Nếu muốn làm nổi bật việc công ty đang dẫn đầu, chúng ta có thể bổ sung nhãn phần trăm chênh lệch (+5%) và phần chú thích bằng chữ ngắn gọn.
> 
> 2. **Về Biểu đồ tròn 3D nghiêng hiển thị Thị phần (Trang 15):**
>    - Việc sử dụng góc nghiêng 3D khiến phần lát cắt 20% nằm ở phía trước trông to hơn cả lát cắt 30% nằm ở phía sau là vi phạm nguyên tắc cốt lõi: *Hình thức phục vụ Chức năng*. Biểu đồ sinh ra là để truyền đạt sự thật một cách dễ hiểu nhất, không nên dùng các hiệu ứng đánh lừa thị giác.
>    - **Hướng điều chỉnh:** Chuyển sang dạng **Biểu đồ thanh ngang phẳng (2D Bar Chart)** hoặc Biểu đồ Donut 2D chuẩn mực, sắp xếp các phần theo thứ tự giảm dần rõ ràng.
> 
> Rất mong phòng Marketing tiếp thu và cập nhật lại bản slide chuẩn xác trước buổi họp tổng kết chiều nay."

---

# PHẦN 3: BÀI HỌC TÂM ĐẮC VÀ CÂU HỎI THẮC MẮC TRÊN LỚP

### 1. Bài học tâm đắc nhất của em:
- Em nhận ra rằng **trực quan hóa dữ liệu là để phục vụ cho việc ra quyết định, không phải là để trang trí cho đẹp**. Việc lạm dụng các hiệu ứng đồ họa 3D cầu kỳ hay cắt xén trục tung có thể làm sai lệch hoàn toàn ý nghĩa của dữ liệu và dẫn tới những quyết định quản trị sai lầm.

### 2. Câu hỏi em muốn xin Thầy hướng dẫn thêm:
> *"Thưa Thầy, đối với các hệ thống dữ liệu lớn lên tới hàng chục triệu bản ghi, nếu em vẽ biểu đồ trực tiếp từ các công cụ như Apache Hue thì có nguy cơ làm chậm hệ thống máy chủ không ạ? Doanh nghiệp thường tổ chức các tầng bảng dữ liệu tổng hợp sẵn (Aggregated Tables/OLAP) như thế nào để vừa tiết kiệm tài nguyên vừa vẽ biểu đồ mượt mà vậy Thầy?"*
