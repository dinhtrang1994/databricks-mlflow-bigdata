# QUY TẮC BẢO ĐẢM TRÌNH BÀY HÌNH ẢNH TRONG BÁO CÁO WORD (.DOCX)

Tài liệu này quy chuẩn 6 nguyên tắc kỹ thuật để **triệt tiêu hoàn toàn lỗi chồng hình, chồng chữ** khi chèn ảnh vào tài liệu Word học thuật:

---

### 1. Line Spacing của Đoạn chứa Hình BẮT BUỘC là `1.0` (Single)
* **Hiện tượng:** Nếu đoạn văn chứa hình có khoảng cách dòng đặt cố định theo điểm Pt (ví dụ `14pt` hoặc `18pt` - "Exactly"), Word sẽ ép chiều cao cả đoạn chỉ cao đúng 14pt. Ảnh cao 200pt sẽ bị cắt hoặc các dòng chữ phía sau sẽ trồi lên đè nát bức ảnh (chồng chữ).
* **Giải pháp:** Đoạn văn chứa hình phải luôn luôn đặt giãn dòng `line_spacing = 1.0` (Single Line).

### 2. Tách Biệt Đoạn Văn Giữa Hình và Chú Thích (Caption)
* Tuyệt đối **không gõ chú thích cùng một đoạn văn với hình ảnh**.
* **Đoạn 1:** Chỉ chứa duy nhất hình ảnh, căn giữa (`Center`), khoảng cách trên 10pt, khoảng cách dưới 2pt.
* **Đoạn 2:** Chứa dòng chú thích (*Hình X.Y: ...*), căn giữa, chữ nghiêng (Italic), 9.5pt - 10pt, khoảng cách dưới 12pt để cách xa đoạn văn tiếp theo.

### 3. Bật Thuộc Tính Khóa Đoạn `keep_with_next = True`
* Bật `keep_with_next = True` trên đoạn văn chứa hình để Word tự động ghim hình ảnh đi liền với chú thích ngay bên dưới, tránh tình trạng "hình ở trang trước, chú thích rớt sang trang sau".

### 4. Giới Hạn Chiều Rộng Vùng In (Max Width <= 5.6 inches)
* Trang giấy A4 rộng 8.27 inches, trừ lề trái 1.18 inches (3cm) và lề phải 0.79 inches (2cm) thì chiều rộng tối đa là 6.3 inches.
* Chiều rộng hình ảnh đẹp nhất và an toàn nhất là từ **5.2 đến 5.6 inches**. Không để hình rộng quá 5.8 inches tránh bị đẩy trang đột ngột.

### 5. Dùng Chế Độ In-Line With Text (Nội dòng)
* Hình ảnh phải ở chế độ **In-line with Text** (nằm trên luồng văn bản như một ký tự lớn).
* Không chọn chế độ Wrap Text dạng "Square", "Behind text", "In front of text" vì chế độ nổi (Floating) sẽ khiến hình trôi lung tung khi mở trên các phiên bản Word khác nhau.

### 6. Kiểm Tra File Tồn Tại Trước Khi Tạo Khung
* Trước khi gọi hàm chèn hình, code phải kiểm tra file ảnh có tồn tại trên ổ đĩa hay không để tránh sinh ra paragraph rỗng gây lỗi layout trang.
