# BÁO CÁO TỰ HỌC & BÀI LÀM Ở NHÀ — BUỔI 19
**Chủ đề:** Machine Learning trên Đám mây (AWS SageMaker, Azure ML) & Cấu trúc Dữ liệu Phân tán Spark MLlib  
**Học phần:** Big Data Modeling and AI  
**Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
**Mã số sinh viên (MSSV):** 2403700115  
**Trường:** Đại học Quản lý và Công nghệ TPHCM (UMT)  

---

# PHẦN 1: CÂU TRẢ LỜI 5 CÂU HỎI TỰ KIỂM TRA (PHẦN 6)

### Câu 1: (R/U) Phân biệt sự khác nhau giữa Dense Vector và Sparse Vector trong Apache Spark MLlib. Cú pháp khởi tạo một `SparseVector` trong PySpark gồm những tham số bắt buộc nào?

**Thưa Thầy, em xin trình bày câu trả lời như sau:**

* **Phân biệt Dense Vector và Sparse Vector:**
  - **Dense Vector (Vector dày đặc):** Là dạng vector lưu trữ toàn bộ tất cả các phần tử theo thứ tự tuần tự trong bộ nhớ, bao gồm cả các phần tử mang giá trị 0. Kiểu vector này phù hợp với các tập dữ liệu có ít giá trị 0 (như số đo cảm biến, các chỉ số tài chính thông thường).
  - **Sparse Vector (Vector thưa thớt):** Là dạng vector chỉ lưu trữ tổng kích thước của vector cùng với danh sách vị trí chỉ mục (indices) và giá trị (values) của những ô thực sự khác 0; các ô mang giá trị 0 sẽ được bỏ qua không cần cấp phát ô nhớ. Cấu trúc này giúp tiết kiệm rất nhiều dung lượng RAM khi làm việc với các ma trận có độ thưa lớn như xử lý ngôn ngữ tự nhiên (NLP) hay dữ liệu giỏ hàng.

* **Cú pháp khởi tạo `SparseVector` trong PySpark:**
  Để khởi tạo một vector thưa bằng PySpark, ta sử dụng hàm `Vectors.sparse()` với **3 tham số bắt buộc**:
  ```python
  from pyspark.ml.linalg import Vectors

  # Cú pháp: Vectors.sparse(size, indices, values)
  vector_thua = Vectors.sparse(1000, [12, 405, 890], [250000.0, 120000.0, 500000.0])
  ```
  - `size` (kiểu số nguyên): Tổng số chiều của vector.
  - `indices` (danh sách số nguyên): Các vị trí chỉ mục mang giá trị khác 0 (đánh số từ 0 và phải sắp xếp tăng dần).
  - `values` (danh sách số thực): Các giá trị tương ứng tại từng vị trí chỉ mục nói trên.

---

### Câu 2: (R/U) Nêu tên và chức năng chính của 3 dịch vụ thành phần trong hệ sinh thái AWS SageMaker (Data Wrangler, Ground Truth, Pipelines).

**Thưa Thầy, qua tìm hiểu tài liệu về AWS SageMaker, em xin tóm tắt 3 dịch vụ thành phần như sau:**

1. **Amazon SageMaker Data Wrangler:**
   - *Chức năng:* Giúp người làm dữ liệu kết nối, khám phá, làm sạch và chuẩn bị các biến đặc trưng (Feature Engineering) thông qua giao diện trực quan một cách nhanh chóng. Công cụ này tích hợp sẵn hàng trăm thao tác xử lý dữ liệu thông dụng mà không đòi hỏi phải viết quá nhiều code, đồng thời có thể trích xuất ra quy trình xử lý tự động để chạy trên diện rộng.

2. **Amazon SageMaker Ground Truth:**
   - *Chức năng:* Hỗ trợ gán nhãn cho tập dữ liệu thô (Data Labeling). Dịch vụ này kết hợp giữa mô hình học máy tự động gắn nhãn cho các dữ liệu dễ và chuyển tiếp các mẫu dữ liệu phức tạp cho con người kiểm tra, giúp doanh nghiệp xây dựng tập dữ liệu huấn luyện có nhãn chất lượng cao với chi phí hợp lý.

3. **Amazon SageMaker Pipelines:**
   - *Chức năng:* Đóng vai trò là công cụ CI/CD chuyên biệt cho quy trình học máy (MLOps). Dịch vụ này giúp kết nối các bước từ tiền xử lý dữ liệu, huấn luyện mô hình, đánh giá kết quả cho đến khâu đóng gói triển khai lên máy chủ thật thành một luồng công việc tự động hóa hoàn chỉnh.

---

### Câu 3: (Ap) Cho một mảng đặc trưng gồm 1,000 chiều của một khách hàng mua sắm online, trong đó chỉ có 3 sản phẩm có giá trị mua hàng: Sản phẩm ở vị trí index 12 có giá trị 250,000 VNĐ; index 405 có giá trị 120,000 VNĐ; index 890 có giá trị 500,000 VNĐ; tất cả 997 vị trí còn lại đều bằng 0. Hãy viết cấu trúc biểu diễn vector này dưới dạng Sparse Vector.

**Thưa Thầy, em xin viết cấu trúc vector này như sau:**

* Biểu diễn dạng toán học: 
  $$\mathbf{v} = (1000, [12, 405, 890], [250000.0, 120000.0, 500000.0])$$

* Khai báo trong PySpark:
```python
from pyspark.ml.linalg import Vectors

# Khởi tạo vector thưa đại diện cho lịch sử mua sắm của khách hàng
customer_sparse_vector = Vectors.sparse(
    1000, 
    [12, 405, 890], 
    [250000.0, 120000.0, 500000.0]
)

print(customer_sparse_vector)
```

---

### Câu 4: (Ap) Một sàn thương mại điện tử cần lưu trữ ma trận tương tác giữa 2 triệu người dùng và 100,000 mặt hàng (User-Item Matrix). Giữa `RowMatrix`, `IndexedRowMatrix` và `CoordinateMatrix`, loại ma trận nào là tối ưu nhất? Giải thích tại sao.

**Thưa Thầy, theo em cấu trúc tối ưu nhất trong trường hợp này là `CoordinateMatrix` (Ma trận Tọa độ).**

* **Lý do lựa chọn:**
  1. **Độ thưa cực kỳ lớn của dữ liệu thực tế:** Kích thước toàn phần của ma trận này lên tới $2,000,000 \times 100,000 = 200 \text{ tỷ phần tử}$. Tuy nhiên trên sàn thương mại điện tử, trung bình một người dùng chỉ xem hoặc mua khoảng vài món đến vài chục món hàng, nên có tới hơn 99.9% số ô trong ma trận là các giá trị rỗng.
  2. **Hạn chế của hai loại ma trận còn lại:**
     - `RowMatrix` không lưu chỉ mục định danh của dòng, khiến chúng ta bị mất thông tin mã khách hàng (`userId`), không thể ánh xạ kết quả gợi ý về cho từng người.
     - `IndexedRowMatrix` lưu mỗi dòng là một cặp `(ID, Vector)`. Mặc dù Vector có thể là vector thưa, Spark vẫn phải quản lý hàng triệu đối tượng vector riêng biệt, gây áp lực rất lớn lên bộ nhớ RAM và quá trình trao đổi dữ liệu (Shuffle) giữa các máy trạm.
  3. **Ưu thế của `CoordinateMatrix`:**
     - Cấu trúc này lưu trữ dữ liệu dưới dạng các bản ghi tọa độ `MatrixEntry(i, j, value)` tương ứng là `(userId, itemId, rating)`.
     - Bộ nhớ chỉ cần cấp phát cho đúng những lần người dùng có tương tác mua hàng thật sự (nếu có 10 triệu lượt mua thì chỉ lưu 10 triệu bản ghi thay vì 200 tỷ ô). Đây cũng chính là cấu trúc đầu vào tiêu chuẩn giúp các thuật toán phân rã ma trận như ALS chạy song song mượt mà trên cụm phân tán Spark.

---

### Câu 5: (An/Ev) So sánh sự đánh đổi giữa việc sử dụng Dịch vụ AI đóng gói sẵn (như Azure Cognitive Services: Vision/Speech APIs) và việc Tự xây dựng mô hình học máy tùy biến trên Spark MLlib. Khi nào doanh nghiệp nên mua (Buy/SaaS) và khi nào nên tự xây (Build)?

**Thưa Thầy, em xin so sánh sự đánh đổi giữa hai phương án này qua các khía cạnh:**

* **Về tốc độ triển khai và chi phí ban đầu:**
  - *Dịch vụ AI đóng gói sẵn (Mua - Buy):* Giúp triển khai cực kỳ nhanh chóng. Doanh nghiệp chỉ cần gọi API có sẵn là có thể đưa tính năng vào ứng dụng sau vài ngày mà không cần đầu tư máy chủ đắt tiền hay thuê nhiều chuyên gia AI.
  - *Tự xây dựng trên Spark MLlib (Xây - Build):* Tốn nhiều thời gian (thường mất vài tháng) để chuẩn bị hạ tầng cụm máy chủ phân tán, thu thập dữ liệu và tuyển dụng đội ngũ Data Engineer/Data Scientist để huấn luyện mô hình từ đầu.

* **Về chi phí vận hành lâu dài và tính bảo mật:**
  - *Dịch vụ AI có sẵn:* Nếu lượng người dùng tăng vọt lên hàng triệu lượt gọi mỗi ngày, chi phí trả tiền API sẽ tăng rất nhanh. Ngoài ra, việc gửi dữ liệu khách hàng lên máy chủ đám mây của bên thứ ba có thể tiềm ẩn rủi ro về quyền riêng tư và bí mật kinh doanh.
  - *Tự xây dựng mô hình:* Chi phí ban đầu cao nhưng chi phí biên khi vận hành lâu dài lại rất thấp vì chạy trên hạ tầng riêng của doanh nghiệp. Dữ liệu được bảo mật tuyệt đối trong mạng nội bộ và mô hình có thể tùy biến linh hoạt theo đúng nghiệp vụ riêng biệt của công ty.

* **Định hướng lựa chọn khi nào nên Mua và khi nào nên Tự xây:**
  - **Doanh nghiệp NÊN MUA (Buy):** Đối với các tính năng mang tính phổ thông, hỗ trợ trải nghiệm nhưng không phải là lợi thế cạnh tranh cốt lõi của công ty (ví dụ: tính năng OCR đọc chữ từ hóa đơn đỏ, nhận diện giọng nói hỗ trợ tổng đài, dịch văn bản tự động). Các bài toán này bên ngoài đã làm rất chuẩn, tự xây lại sẽ rất tốn kém và không cần thiết.
  - **Doanh nghiệp NÊN TỰ XÂY (Build):** Đối với các bài toán gắn liền với "bí quyết kinh doanh" và tài sản dữ liệu độc quyền của công ty (ví dụ: mô hình chấm điểm tín dụng duyệt vay của ngân hàng, thuật toán gợi ý sản phẩm cho sàn thương mại điện tử, mô hình cảnh báo gian lận thẻ). Những hệ thống này cần độ bảo mật cao và sự am hiểu nghiệp vụ mà các API đóng gói sẵn bên ngoài không thể đáp ứng được.

---

# PHẦN 2: BÁO CÁO KẾT QUẢ THỰC HÀNH VỚI AI (PROMPT 2 & PROMPT 3)

### 1. Báo cáo Prompt 2: Thiết kế cấu trúc dữ liệu thưa trong Spark cho bài toán phát hiện tin nhắn rác (Spam Detection)

* **Bối cảnh bài toán:** Từ điển từ vựng của hệ thống có kích thước $V = 20,000$ từ. Một tin nhắn cụ thể kích hoạt 6 từ ở các vị trí index: `[120, 450, 2300, 8910, 14500, 18200]` với tần suất xuất hiện đều là `1.0`.

#### (1) Đoạn mã PySpark khởi tạo:
```python
from pyspark.ml.linalg import Vectors
from pyspark.ml.feature import LabeledPoint

# 1. Khởi tạo SparseVector cho tin nhắn
vocab_size = 20000
indices = [120, 450, 2300, 8910, 14500, 18200]
values = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0]

msg_vector = Vectors.sparse(vocab_size, indices, values)

# 2. Đóng gói vào đối tượng LabeledPoint với nhãn Spam = 1.0
spam_record = LabeledPoint(label=1.0, features=msg_vector)

print("Kết quả khởi tạo LabeledPoint:")
print(spam_record)
```

#### (2) Ước tính lượng bộ nhớ RAM tiết kiệm được cho 10 triệu tin nhắn:
Theo chuẩn lưu trữ của máy tính, một số thực (Double) chiếm 8 bytes, và một số nguyên chỉ mục (Integer) chiếm 4 bytes:

* **Nếu dùng DenseVector (lưu đủ 20,000 số cho mỗi tin nhắn):**
  - Dung lượng 1 tin nhắn: $20,000 \times 8 \text{ bytes} = 160,000 \text{ bytes} \approx 160 \text{ KB}$.
  - Dung lượng cho 10 triệu tin nhắn: 
    $$10,000,000 \times 160 \text{ KB} \approx 1,600,000,000 \text{ KB} \approx \mathbf{1,600 \text{ GB (khoảng 1.6 TB RAM)}}.$$
  *(Mức dung lượng này đòi hỏi một cụm máy chủ rất lớn và tốn nhiều chi phí).*

* **Nếu dùng SparseVector (chỉ lưu 6 vị trí khác 0):**
  - Dung lượng 1 tin nhắn gồm 6 chỉ số và 6 giá trị: $(6 \times 4 \text{ bytes}) + (6 \times 8 \text{ bytes}) = 24 + 48 = 72 \text{ bytes}$.
  - Dung lượng cho 10 triệu tin nhắn: 
    $$10,000,000 \times 72 \text{ bytes} = 720,000,000 \text{ bytes} \approx \mathbf{0.72 \text{ GB (khoảng 720 MB RAM)}}.$$

* **Kết luận:**
  $$\text{Tỷ lệ tiết kiệm bộ nhớ} = \frac{1600 - 0.72}{1600} \times 100\% \approx \mathbf{99.95\%}.$$
  - Việc chuyển sang dùng `SparseVector` đã giúp giảm dung lượng RAM cần dùng từ 1.6 TB xuống còn chưa đầy 1 GB, giúp em có thể chạy thử nghiệm bài toán ngay trên một máy tính cá nhân thông thường.

---

### 2. Báo cáo Prompt 3: Phản biện bài toán đưa 10 triệu hồ sơ giao dịch ngân hàng lên đám mây Azure ML

Dưới góc nhìn của một người làm quản trị rủi ro thông tin trong ngân hàng, em nhận thấy việc chuyển ngay 10 triệu bản ghi thông tin tài khoản và lịch sử giao dịch lên đám mây công cộng tiềm ẩn 3 rủi ro lớn:

1. **Rủi ro về tuân thủ quy định pháp luật (Nghị định 13/2023/NĐ-CP):**
   - Lịch sử giao dịch và số dư tài khoản của khách hàng thuộc nhóm **dữ liệu cá nhân nhạy cảm**. Theo quy định của Nghị định 13 tại Việt Nam, việc chuyển dữ liệu cá nhân ra máy chủ nước ngoài (nếu trung tâm dữ liệu của nhà cung cấp Cloud đặt ở Singapore hay Hồng Kông) bắt buộc phải thực hiện đánh giá tác động và có sự chấp thuận của cơ quan quản lý nhà nước. Nếu tự ý đưa dữ liệu lên mà không xin phép, ngân hàng sẽ đối mặt với các mức phạt rất nặng và ảnh hưởng trực tiếp đến giấy phép hoạt động.

2. **Rủi ro rò rỉ dữ liệu định danh (PII):**
   - Đưa một khối lượng lớn thông tin tài chính lên Cloud nếu không được mã hóa kỹ càng hoặc bị sơ suất trong cấu hình phân quyền tài khoản quản trị thì nguy cơ bị tấn công mạng là rất cao. Giải pháp an toàn là ngân hàng bắt buộc phải thực hiện khử định danh (Anonymization), mã hóa hoặc băm nhỏ các trường thông tin nhạy cảm (như CCCD, họ tên) trước khi cho dữ liệu rời khỏi hệ thống máy chủ nội bộ.

3. **Vấn đề chi phí truyền tải dữ liệu và phụ thuộc công nghệ (Vendor Lock-in):**
   - Các nhà cung cấp dịch vụ Cloud thường miễn phí khi tải dữ liệu lên nhưng sẽ tính phí khá cao khi truy vấn và kéo khối lượng lớn dữ liệu về (Egress Cost). Đồng thời, nếu lệ thuộc hoàn toàn vào các thuật toán độc quyền của một nền tảng thì sau này ngân hàng muốn chuyển dịch hệ thống sẽ gặp rất nhiều khó khăn và tốn kém chi phí chuyển đổi.

---

# PHẦN 3: GHI CHÉP CÂU HỎI THẮC MẮC ĐỂ TRAO ĐỔI TRÊN LỚP

### Câu hỏi em muốn xin Thầy giải thích thêm:
> *"Thưa Thầy, trong thư viện Spark MLlib, khi nào thì chúng ta nên chuyển đổi từ `CoordinateMatrix` sang dạng `BlockMatrix` ạ? Việc chia nhỏ ma trận thành các khối hình chữ nhật (blocks) như vậy có giúp tăng tốc độ cho các phép nhân ma trận trên cụm máy tính nhiều không Thầy?"*
