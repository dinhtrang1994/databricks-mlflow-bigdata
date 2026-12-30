# BÁO CÁO BÀI TẬP BUỔI 10
**Môn học:** Big Data Storage
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Giải thích hạn chế lớn nhất của HDFS truyền thống khi đối mặt với các tác vụ yêu cầu cập nhật dữ liệu (Update/Delete) và tại sao nó lại được thiết kế dưới dạng chỉ cho phép ghi thêm (Append-only)?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Apache Kudu được coi là giải pháp "lấp đầy khoảng trống" giữa HDFS và Apache HBase. Hãy giải thích bằng lời sự khác biệt của Kudu so với hai hệ thống trên về khả năng hỗ trợ ghi ngẫu nhiên (random write) và quét tuần tự lượng lớn dữ liệu (sequential scan).
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Trình bày định nghĩa về Object Storage (như Amazon S3) và giải thích tại sao nó lại sử dụng cấu trúc "Flat Namespace" thay vì cấu trúc thư mục phân cấp (Hierarchical Namespace) như các hệ thống file truyền thống.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* Phân biệt khái niệm dữ liệu Nóng (Hot), Ấm (Warm) và Lạnh (Cold) trong doanh nghiệp. Nêu 1 ví dụ cụ thể cho từng loại dữ liệu tương ứng của một ứng dụng ngân hàng số.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Chạy môi trường giả lập S3 (MinIO) bằng Docker Compose. Chụp lại kết quả chạy lệnh `docker compose ps` để chứng minh container đang hoạt động bình thường.
- **Kết quả (Ảnh chụp màn hình):** [Chèn ảnh chụp màn hình terminal tại đây]

**Câu 6:** *(Ap)* Viết mã Python sử dụng thư viện `boto3` để kết nối với MinIO và tự động tạo một bucket mới tên là `marketing-campaigns`.
- **Mã nguồn Python:**
```python
# Viết code hoàn chỉnh của bạn ở đây
```
- **Kết quả đầu ra (Output):** [Dán kết quả chạy code ở đây]

**Câu 7:** *(Ap)* Viết mã Python để tải một tệp dữ liệu quảng cáo `q3_ads.txt` từ thư mục `data/` lên bucket `marketing-campaigns` với đường dẫn ảo (Key) là `2026/q3_ads.txt`.
- **Mã nguồn Python:**
```python
# Viết code hoàn chỉnh của bạn ở đây
```
- **Kết quả đầu ra (Output):** [Dán kết quả chạy code ở đây]

**Câu 8:** *(Ap)* Viết mã Python để liệt kê tất cả các đối tượng (objects) đang có trong bucket `marketing-campaigns` và in ra kích thước của từng đối tượng đó.
- **Mã nguồn Python:**
```python
# Viết code hoàn chỉnh của bạn ở đây
```
- **Kết quả đầu ra (Output):** [Dán kết quả chạy code ở đây]

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 9:** *(An/Ev)* Tính toán tỷ lệ phần trăm dung lượng tiết kiệm được khi chuyển đổi từ Replication Factor = 3 sang Erasure Coding $6+3$.
- **Trả lời:** [Viết câu trả lời và phép tính của bạn ở đây]

**Câu 10:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt hiệu năng CPU và băng thông mạng khi chuyển sang Erasure Coding. Tại sao dữ liệu nóng không nên áp dụng EC?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 11:** *(An/Ev)* Phân tích tác động đối với trải nghiệm người dùng khi chuyển tất cả ảnh sản phẩm sang S3 Glacier Flexible Retrieval. Quyết định này đúng hay sai? Tại sao?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 12:** *(An/Ev)* Phân tích sự khác biệt giữa hai mô hình chi phí: CapEx của On-Premise và OpEx của Cloud. Startup nên chọn mô hình nào? Tại sao?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 13:** *(An/Ev)* Giải thích cơ chế "Decoupled Storage and Compute". Ưu điểm lớn nhất so với kiến trúc Hadoop truyền thống là gì?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 14:** *(An/Ev)* Thiết kế chính sách vòng đời dữ liệu (Lifecycle Policy) tối ưu chi phí lưu trữ video giám sát trong 1 năm cho chuỗi cửa hàng vàng bạc đá quý.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 15:** *(An/Ev)* Tính năng "Hierarchical Namespace" mang lại lợi ích gì cho các công cụ phân tích Big Data như Spark trên ADLS Gen2?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Giải thích LRS, ZRS, GRS. Doanh nghiệp nên chọn cơ chế nào để bảo vệ dữ liệu tài chính tối mật quốc gia trước thiên tai?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 17:** *(An/Ev)* Chỉ ra 2 rủi ro khi lưu trữ 100GB log thô/ngày trực tiếp vào MySQL và đề xuất giải pháp thay thế.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* Tại sao chi phí truyền dữ liệu ra ngoài đám mây (Data Egress Fees) được coi là một "bẫy tài chính"? Nêu cách phòng ngừa.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Phản biện ý kiến của CTO: "Lưu trữ trên Cloud công cộng là hoàn toàn không an toàn cho dữ liệu nhạy cảm."
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Đề xuất một giải pháp lưu trữ đám mây ít viết code (low-code/no-code) giúp một công ty logistics nhỏ tự động phân tầng dữ liệu định vị.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]
