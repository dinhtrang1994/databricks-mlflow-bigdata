# CẨM NANG HƯỚNG DẪN CHỈNH SỬA TÀI LIỆU WORD (.DOCX) AN TOÀN
## BẢO VỆ 100% BỐ CỤC HÌNH ẢNH & BẢNG BIỂU HỌC THUẬT

Tài liệu này hướng dẫn bạn cách gõ thêm chữ, xóa bớt nội dung hoặc thay đổi số liệu trong file **`BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx`** bằng Microsoft Word (hoặc WPS Office) mà **hoàn toàn không lo bị lỗi xô lệch, trôi hình, đè chữ hay bung vỡ bảng biểu**.

---

### 1. Cơ Chế Khóa Khối Nguyên Khối (Atomic Block) Đã Được Tích Hợp Sẵn
Trong file Word của đồ án, toàn bộ 6 hình ảnh và chú thích đã được nhúng sẵn 3 thuộc tính khóa OpenXML:
* **`line_spacing = 1.0` (Single):** Cách ly hoàn toàn chiều cao dòng chứa ảnh, triệt tiêu 100% nguy cơ chữ đoạn sau trồi lên đè nát ảnh.
* **`keep_with_next = True` & `<w:keepNext/>`:** Luôn khóa chặt bức ảnh với dòng chú thích bên dưới (*Hình X.Y: ...*).
* **`<w:keepLines/>`:** Ngăn không cho Word ngắt đôi hình ảnh hoặc chú thích sang trang khác.
* **`<w:tblLayout w:type="fixed"/>` & `<w:cantSplit/>`:** Khóa cố định độ rộng từng cột của tất cả các bảng biểu (chuẩn in ấn 6.3 inches).

---

### 2. Bốn (04) Thao Tác Cần Nhớ Khi Chỉnh Sửa Trực Tiếp Trên Word

#### 🟢 Thao tác 1: Gõ thêm hoặc xóa bớt văn bản
* Bạn có thể thoải mái gõ thêm đoạn văn, chèn thêm câu chữ ở bất kỳ vị trí nào trước hoặc sau hình ảnh.
* Khi trang trước hết chỗ, Microsoft Word sẽ **tự động chuyển cả cụm [Hình ảnh + Chú thích] sang trang kế tiếp cùng nhau**, không bao giờ để xảy ra tình trạng "ảnh nằm cuối trang trên còn chú thích rớt sang đầu trang dưới".

#### 🟢 Thao tác 2: Đẩy nội dung sang trang mới (Dùng `Ctrl + Enter`)
* **NÊN LÀM:** Đặt con trỏ chuột trước tiêu đề mục mới và nhấn tổ hợp phím **`Ctrl + Enter`** (Ngắt trang - Page Break).
* **KHÔNG NÊN:** Không gõ phím `Enter` 10-15 lần liên tục để đẩy chữ xuống trang sau, vì thao tác này tạo ra nhiều đoạn văn trống vô hình làm hình ảnh bị đẩy lơ lửng ở vị trí xấu.

#### 🟢 Thao tác 3: Thay thế hoặc chỉnh kích thước hình ảnh
* **Chế độ hiển thị (Wrap Text):** Khi chèn hoặc dán ảnh mới, luôn nhấp chuột phải vào ảnh $\rightarrow$ chọn **Wrap Text** $\rightarrow$ chọn **In Line with Text** (Cùng dòng với văn bản).
* **Tuyệt đối không chọn:** *Square*, *Behind Text*, hoặc *In Front of Text* (các chế độ này là Floating Shape, sẽ làm hình trôi nổi tự do và đè lên chữ).
* **Thay đổi kích thước:** Luôn nhấp giữ chuột ở **4 góc của ảnh** để thu phóng (giúp giữ nguyên tỷ lệ khung hình, không bị bẹp méo chữ trong biểu đồ). Chiều rộng lý tưởng: từ **13.2 cm đến 14.2 cm** (tương đương 5.2 - 5.6 inches).

#### 🟢 Thao tác 4: Chỉnh sửa nội dung bảng biểu
* Tất cả bảng trong bài đã được khóa cố định chiều rộng (Fixed Width) và căn lề khoa học (cột chữ căn trái, cột số căn giữa).
* Bạn có thể nhập thêm chữ vào các ô, chữ sẽ **tự động xuống dòng gọn gàng trong ô** mà không làm bảng bị bung rộng quá lề giấy A4.

---

### 3. Quy Trình Xuất Lại File Tự Động (Nếu Cần Sinh Lại Từ Đầu)
Nếu sau này bạn có chỉnh sửa lớn trong code Python hoặc muốn sinh lại file Word mới tinh:
1. Mở terminal hoặc PowerShell tại thư mục dự án:
   ```bash
   cd "d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan"
   python export_bao_cao_chinh_thuc_docx.py
   ```
2. Hệ thống sẽ tự động tổng hợp toàn bộ nội dung, khóa bố cục chuẩn và xuất ra file Word chính thức tại:
   `d:\Ai\BD2\DO AN\03_Bao_Cao_Tieu_Luan\BAO_CAO_DO_AN_BIGDATA_LATE_DELIVERY.docx`
