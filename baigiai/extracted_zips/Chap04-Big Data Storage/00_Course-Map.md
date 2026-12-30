# Course Map — Chap04: Big Data Storage

Dưới đây là lộ trình chi tiết phân bổ đề cương Chương 4 thành 3 buổi học (từ Buổi 10 đến Buổi 12) theo mô hình AI-First dành cho sinh viên ngành Kinh tế, bám sát các mục tiêu học tập (CLOs) từ file đề cương gốc:

## Mục tiêu học tập (CLOs)
1. **CLO 1**: Phân biệt và lựa chọn đúng giải pháp lưu trữ on-premise (HDFS, Kudu, HBase).
2. **CLO 2**: So sánh được các dịch vụ lưu trữ cloud phổ biến (S3, ADLS Gen2) và phân loại dữ liệu Hot/Warm/Cold.
3. **CLO 3**: Giải thích được đặc điểm, phân loại và trường hợp sử dụng của các hệ quản trị NoSQL (HBase, Cassandra, MongoDB).

---

## Bảng phân bổ lộ trình (Buổi 10 - Buổi 12)

| Buổi | Chủ đề (Ghi rõ Unit, từ Mục số... đến Mục số...) | CLOs | Tự học ở nhà (giờ) | Hình thức kiểm tra trên lớp | Phụ trợ cần thiết | Ghi chú phân bổ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **10** | **[Unit 1: Mục 1.1 - 1.3]** Các giải pháp lưu trữ dữ liệu lớn: On-Premise (HDFS, Kudu, HBase, Erasure Coding) & Public Cloud (S3, ADLS Gen2) | CLO 1, CLO 2 | ~5 giờ | Thảo luận tình huống (mini-case) chọn giải pháp lưu trữ và phân tầng dữ liệu Hot/Warm/Cold cho doanh nghiệp bán lẻ. | Kiến thức cơ bản về hệ thống file (File System), mạng máy tính cơ bản, mô hình Cloud Computing. | Tập trung vào việc so sánh kiến trúc lưu trữ truyền thống (On-Premise) với Cloud-Native và tối ưu chi phí lưu trữ. |
| **11** | **[Unit 2: Mục 2.1 - 2.3]** Tổng quan NoSQL & Cơ sở dữ liệu hướng cột (Apache HBase & Cassandra) | CLO 3 | ~5.5 giờ | Vẽ sơ đồ luồng đọc/ghi dữ liệu của Cassandra + Vấn đáp nhanh về định lý CAP và thực hành lệnh HBase Shell cơ bản. | Mô hình dữ liệu quan hệ (RDBMS), khái niệm khóa chính/khóa ngoại, giao dịch ACID. | Giúp sinh viên chuyển dịch tư duy từ SQL sang NoSQL và làm quen với mô hình lưu trữ dạng cột (Column-family). |
| **12** | **[Unit 2: Mục 2.4]** Cơ sở dữ liệu hướng tài liệu (MongoDB) & So sánh các mô hình NoSQL | CLO 3 | ~5.5 giờ | Demo thực hành viết Aggregation Pipeline trong MongoDB + Thảo luận so sánh trade-off giữa HBase, Cassandra, MongoDB cho bài toán kinh tế. | Cấu trúc dữ liệu JSON/BSON, tư duy gom nhóm dữ liệu (Group by/Aggregation). | Đi sâu vào dạng tài liệu phổ biến (Document-oriented) và tổng kết toàn bộ chương để sinh viên biết cách chọn loại DB phù hợp. |
