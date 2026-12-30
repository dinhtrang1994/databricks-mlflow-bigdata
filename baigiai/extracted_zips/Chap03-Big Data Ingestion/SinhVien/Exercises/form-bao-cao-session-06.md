# BÁO CÁO BÀI TẬP BUỔI 06
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Giải thích sự khác biệt cốt lõi giữa di chuyển dữ liệu dạng lô (Batch Migration - Sqoop) và thu thập dữ liệu dạng dòng liên tục (Streaming Collection - Flume). Nêu 1 ví dụ cụ thể cho mỗi loại.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Tại sao nói Apache Sqoop thực chất chỉ là một chương trình sinh mã (code generator) chạy MapReduce chứ bản thân nó không có tiến trình chạy nền (daemon service)?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Trình bày vai trò của 3 thành phần chính trong một Flume Agent: Source, Channel, và Sink. Giải thích tại sao giao dịch dữ liệu chỉ hoàn tất khi ghi xong vào Sink.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* So sánh ưu nhược điểm về mặt hiệu năng và an toàn dữ liệu giữa hai loại bộ đệm trung gian trong Flume: Memory Channel và File Channel.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết câu lệnh Sqoop để nhập (import) toàn bộ dữ liệu từ bảng `customer_orders` trong MariaDB vào thư mục `/user/hadoop/orders` trên HDFS.
- **Câu lệnh Sqoop:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 6:** *(Ap)* Viết câu lệnh Sqoop để nhập dữ liệu từ MariaDB vào HDFS nhưng giới hạn chỉ sử dụng duy nhất 1 Mapper.
- **Câu lệnh Sqoop:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 7:** *(Ap)* Hoàn thiện câu lệnh Sqoop import thực hiện nhập dữ liệu tăng trưởng (Incremental Import) theo chế độ `append`.
- **Câu lệnh Sqoop hoàn chỉnh:**
```bash
# Viết lệnh hoàn chỉnh của bạn ở đây
```

**Câu 8:** *(Ap)* Viết câu lệnh Sqoop import sử dụng chế độ `lastmodified` dựa trên cột thời gian `created_at` để cập nhật các dòng dữ liệu sau thời điểm `2026-06-28 00:00:00`.
- **Câu lệnh Sqoop:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 9:** *(Ap)* Viết câu lệnh Sqoop export để xuất ngược dữ liệu từ thư mục `/user/hadoop/processed_reports` trên HDFS về bảng `monthly_reports` trong MariaDB.
- **Câu lệnh Sqoop:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 10:** *(Ap)* Viết câu lệnh Sqoop export có sử dụng tham số `--staging-table` để tránh lỗi lưu dữ liệu dở dang.
- **Câu lệnh Sqoop:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 11:** *(Ap)* Viết cấu hình cho một Flume Agent (đặt tên là `a1`) có Source đọc từ Netcat, lưu trong Memory Channel, và in ra Logger Sink.
- **Nội dung cấu hình Flume:**
```properties
# Dán cấu hình hoàn chỉnh của bạn ở đây
```

**Câu 12:** *(Ap)* Viết lệnh Docker để khởi chạy Flume Agent sử dụng file cấu hình vừa viết.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 13:** *(Ap)* Chụp lại màn hình log của Flume hiển thị thông điệp "Hello Big Data" nhận được từ Netcat.
- **Kết quả (Ảnh chụp màn hình):** [Chèn ảnh chụp màn hình tại đây]

**Câu 14:** *(Ap)* Viết cấu hình thay đổi Sink của Flume Agent từ Logger sang HDFS Sink để tự động lưu vào HDFS.
- **Nội dung cấu hình Sink mới:**
```properties
# Viết cấu hình của bạn ở đây
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích rủi ro khi chạy lệnh Sqoop import với số lượng mappers quá lớn đối với cơ sở dữ liệu giao dịch trực tiếp. Đề xuất giải pháp kiểm soát tải.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Bảng dữ liệu không có khóa chính tự tăng và cột thời gian cập nhật thì có thể chạy Incremental Import bằng Sqoop được không? Tại sao?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 17:** *(An/Ev)* Phân tích hiện tượng mất dữ liệu khi mất điện của Memory Channel. Doanh nghiệp thu thập log giao dịch tài chính có nên dùng Memory Channel không? Tại sao?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* Giải thích cách thức Flume xử lý lỗi khi kết nối mạng giữa Flume Agent và HDFS bị ngắt đột ngột.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Phản biện đề xuất: "Dùng script Python quét log và chạy lệnh Sqoop import mỗi 5 phút để đưa dữ liệu lên HDFS thay vì dùng Flume."
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Doanh nghiệp phân tích dữ liệu mạng xã hội thời gian thực nên chọn Sqoop hay Flume làm công cụ thu thập? Giải thích lý do.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]
