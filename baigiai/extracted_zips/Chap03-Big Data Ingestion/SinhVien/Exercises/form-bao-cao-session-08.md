# BÁO CÁO BÀI TẬP BUỔI 08
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Apache NiFi được xây dựng dựa trên mô hình lý thuyết nào? Giải thích khái niệm "FlowFile", "Processor" và "Connection" trong mô hình này.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Giải thích khái niệm "Back Pressure" trong Apache NiFi. Tại sao việc cấu hình Back Pressure lại là một bước bắt buộc để bảo vệ hệ thống?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Trình bày tính năng "Data Provenance" (Truy vết dữ liệu) trong NiFi. Tính năng này hỗ trợ như thế nào cho quá trình sửa lỗi và kiểm toán dữ liệu?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* So sánh sự khác biệt lớn về mặt kiến trúc và công nghệ giữa phiên bản Apache NiFi 1.x và Apache NiFi 2.x mới nhất.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết tệp cấu hình dịch vụ Apache NiFi trong `docker-compose.yml` để khởi chạy container trên cổng 8443.
- **Mã cấu hình YAML:**
```yaml
# Hoàn thiện cấu hình của bạn ở đây
```

**Câu 6:** *(Ap)* Chụp lại màn hình giao diện NiFi Canvas trống sau khi đăng nhập thành công.
- **Kết quả (Ảnh chụp màn hình):** [Chèn ảnh chụp màn hình tại đây]

**Câu 7:** *(Ap)* Thiết kế luồng xử lý đơn giản: Tự động sinh dữ liệu -> Ghi xuống đĩa. Cho biết tên của 2 Processors tương ứng cần dùng.
- **Trả lời:** [Viết tên 2 Processors ở đây]

**Câu 8:** *(Ap)* Cấu hình bộ xử lý sinh dữ liệu tự động `GenerateFlowFile`. Mô tả các bước thực hiện trên giao diện.
- **Mô tả các bước cấu hình:** [Viết mô tả ở đây]

**Câu 9:** *(Ap)* Thực hiện kết nối (Connection) giữa hai Processors. Chỉ ra cách thiết lập mối quan hệ kết nối (Relationship) là `success`.
- **Mô tả cách cấu hình:** [Viết mô tả ở đây]

**Câu 10:** *(Ap)* Cấu hình cơ chế Back Pressure cho đường kết nối: Giới hạn 10 bản ghi và 10 KB. Chụp ảnh giao diện cấu hình này.
- **Kết quả (Ảnh chụp màn hình):** [Chèn ảnh chụp màn hình tại đây]

**Câu 11:** *(Ap)* Khởi động Processor 1 và dừng Processor 2. Chụp lại màn hình khi Connection đạt trạng thái bị kích hoạt Back Pressure.
- **Kết quả (Ảnh chụp màn hình):** [Chèn ảnh chụp màn hình tại đây]

**Câu 12:** *(Ap)* Mô tả cách cấu hình Processor `PutFile` để ghi dữ liệu nhận được vào thư mục `/opt/nifi/nifi-current/output_data`.
- **Mô tả cách cấu hình:** [Viết mô tả ở đây]

**Câu 13:** *(Ap)* Viết lệnh Docker để kiểm tra xem các tệp tin dữ liệu đã được ghi thành công vào thư mục vật lý trong container hay chưa.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 14:** *(Ap)* Giải thích cách sử dụng tính năng Process Group để nhóm toàn bộ luồng xử lý trên lại thành một khối duy nhất.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa việc sử dụng công cụ ETL kéo thả trực quan (NiFi) và việc viết code xử lý dữ liệu (Python/Spark).
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Tại sao việc lọc dữ liệu dựa trên thuộc tính (Attributes) lại nhanh và tốn ít bộ nhớ RAM hơn rất nhiều so với việc lọc dựa trên nội dung (Content) của FlowFile?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 17:** *(An/Ev)* Nếu hệ thống NiFi bị khởi động lại đột ngột do mất điện, các dữ liệu FlowFile đang nằm trong hàng đợi có bị mất không? Giải thích dựa trên FlowFile Repository và Content Repository.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* Đường truyền mạng của các chi nhánh vùng sâu vùng xa rất yếu và thường bị ngắt kết nối. Cơ chế cấu hình Back Pressure và bộ đệm trên đĩa của NiFi giúp đảm bảo không bị mất dữ liệu như thế nào?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Phản biện nhận định: "Apache NiFi là một công cụ xử lý dữ liệu lớn (ETL), vì vậy chúng ta nên sử dụng nó để thực hiện các phép toán phân tích dữ liệu phức tạp."
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Kết nối Apache NiFi để lấy dữ liệu từ các máy cảm biến IoT (tần suất gửi dữ liệu 100,000 sự kiện/giây). Phân tích các điểm nghẽn có thể xảy ra và đề xuất phương án mở rộng.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]
