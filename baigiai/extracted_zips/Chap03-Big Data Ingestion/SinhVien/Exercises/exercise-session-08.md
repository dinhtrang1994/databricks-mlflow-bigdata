# BÀI TẬP BUỔI 08
## Chủ đề: Pipeline xử lý dữ liệu low-code bằng Apache NiFi

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vẽ luồng xử lý và cấu hình Back Pressure trực tiếp trên NiFi Canvas + Vấn đáp nhóm về tính năng NiFi 2.x, bảo mật và kết nối Hadoop HDFS.
> Bài tập này giúp sinh viên làm quen với giao diện trực quan NiFi Canvas, thiết lập các bộ xử lý dữ liệu (Processors) và thiết lập cơ chế kiểm soát dòng chảy dữ liệu (Back Pressure).

### Mục tiêu học thuật
- **[CLO1]**: Sử dụng Apache NiFi để thu thập và xử lý dữ liệu lớn bằng giao diện trực quan (Low-code).
- **[CLO1]**: Cấu hình các cơ chế quản lý tài nguyên hệ thống (Back Pressure) và tổ chức luồng xử lý phức tạp (Process Groups).

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Mock JSON Records | Dữ liệu giao dịch bán hàng giả lập do NiFi tự sinh bằng Processor `GenerateFlowFile` | Thực hành các thao tác chuyển đổi định dạng và lọc dữ liệu |

### Thiết lập môi trường
```bash
# Khởi động dịch vụ Apache NiFi bằng Docker
docker compose up -d
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── docker-compose.yml    ← File cấu hình container NiFi
└── output/               ← Lưu trữ file kết quả xuất ra từ NiFi
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Apache NiFi được xây dựng dựa trên mô hình lý thuyết nào? Giải thích khái niệm "FlowFile", "Processor" và "Connection" trong mô hình này.

2. *(R/U)* Giải thích khái niệm "Back Pressure" trong Apache NiFi. Tại sao việc cấu hình Back Pressure lại là một bước bắt buộc để bảo vệ hệ thống khỏi bị quá tải RAM/Disk?

3. *(R/U)* Trình bày tính năng "Data Provenance" (Truy vết dữ liệu) trong NiFi. Tính năng này hỗ trợ như thế nào cho quá trình sửa lỗi (debugging) và kiểm toán dữ liệu của doanh nghiệp?

4. *(R/U)* So sánh sự khác biệt lớn về mặt kiến trúc và công nghệ giữa phiên bản Apache NiFi 1.x và Apache NiFi 2.x mới nhất (Ví dụ: sự hỗ trợ tốt hơn cho Java phiên bản cao, tối giản các cấu hình cũ).

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Viết tệp cấu hình dịch vụ Apache NiFi trong `docker-compose.yml` để khởi chạy container trên cổng 8443 (NiFi 2.x mặc định sử dụng HTTPS). Điền vào phần còn thiếu:

   ```yaml
   version: '3'
   services:
     nifi:
       image: apache/nifi:2.0.0-M2
       container_name: nifi_server
       ports:
         - "8443:8443"
       environment:
         - SINGLE_USER_CREDENTIALS_USERNAME=nifi_admin
         - SINGLE_USER_CREDENTIALS_PASSWORD=___ # Điền mật khẩu tối thiểu 12 ký tự
   ```

6. *(Ap)* Khởi chạy container NiFi, truy cập vào giao diện Web UI tại địa chỉ `https://localhost:8443/nifi/` và chụp lại màn hình giao diện NiFi Canvas trống sau khi đăng nhập thành công.

7. *(Ap)* Thiết kế một luồng xử lý dữ liệu đơn giản trên NiFi Canvas: Tự động sinh dữ liệu $\rightarrow$ Ghi dữ liệu xuống ổ đĩa cục bộ. Cho biết tên của 2 Processors tương ứng cần kéo thả vào Canvas để thực hiện luồng này.

8. *(Ap)* Cấu hình bộ xử lý sinh dữ liệu tự động `GenerateFlowFile`: Thiết lập thuộc tính `Custom Text` chứa nội dung JSON bán hàng `{ "order_id": 1, "amount": 250 }`, và thiết lập `Run Schedule` chạy mỗi 5 giây một lần. Hãy mô tả các bước thực hiện trên giao diện.

9. *(Ap)* Thực hiện kết nối (Connection) giữa hai Processors ở câu 7. Chỉ ra cách thiết lập mối quan hệ kết nối (Relationship) là `success` để chuyển dữ liệu đi tiếp.

10. *(Ap)* Cấu hình cơ chế **Back Pressure** cho đường kết nối vừa tạo ở câu 9: Thiết lập giới hạn số lượng FlowFile tối đa là 10 bản ghi (`Back Pressure Object Threshold`) và dung lượng tối đa là 10 KB (`Back Pressure Data Size Threshold`). Chụp ảnh giao diện cấu hình này.

11. *(Ap)* Khởi động Processor thứ nhất (`GenerateFlowFile`) nhưng tạm dừng (Stop) Processor thứ hai. Quan sát dòng chảy dữ liệu bị tắc nghẽn ở Connection. Chụp lại màn hình khi Connection đạt trạng thái bị kích hoạt Back Pressure (đường kết nối chuyển sang màu đỏ hoặc hiển thị cảnh báo).

12. *(Ap)* Mô tả cách cấu hình Processor `PutFile` để ghi dữ liệu nhận được vào thư mục `/opt/nifi/nifi-current/output_data` bên trong container.

13. *(Ap)* Viết lệnh Docker để kiểm tra xem các tệp tin dữ liệu đã được ghi thành công vào thư mục vật lý `/opt/nifi/nifi-current/output_data` hay chưa.

14. *(Ap)* Giải thích cách sử dụng tính năng **Process Group** để nhóm toàn bộ luồng xử lý trên lại thành một khối duy nhất giúp màn hình Canvas trở nên gọn gàng.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa việc sử dụng công cụ ETL kéo thả trực quan (Low-code như Apache NiFi) và việc viết code xử lý dữ liệu bằng lập trình (như dùng Python/Spark). Khi nào doanh nghiệp nên chọn NiFi?

16. *(An/Ev)* Trong NiFi, dữ liệu FlowFile được chia làm hai phần: **Attributes** (siêu dữ liệu dưới dạng Key-Value) và **Content** (nội dung dữ liệu thực tế). Tại sao việc lọc dữ liệu dựa trên thuộc tính (Attributes) lại nhanh và tốn ít bộ nhớ RAM hơn rất nhiều so với việc lọc dựa trên nội dung (Content)?

17. *(An/Ev)* Nếu hệ thống NiFi bị khởi động lại đột ngột do mất điện, các dữ liệu FlowFile đang nằm trong hàng đợi (Connections) có bị mất không? Hãy giải thích dựa trên cơ chế lưu trữ của hai kho lưu trữ: FlowFile Repository và Content Repository.

18. *(An/Ev)* Tình huống doanh nghiệp: Một ngân hàng muốn chuyển dữ liệu giao dịch từ 100 chi nhánh về trung tâm. Đường truyền mạng của các chi nhánh vùng sâu vùng xa rất yếu và thường bị ngắt kết nối. Hãy phân tích xem cơ chế cấu hình Back Pressure và bộ đệm trên đĩa của NiFi giúp đảm bảo không bị mất mát dữ liệu như thế nào.

19. *(An/Ev)* Lập luận phản biện: Một kỹ sư tuyên bố: "Apache NiFi là một công cụ xử lý dữ liệu lớn (ETL), vì vậy chúng ta nên sử dụng nó để thực hiện các phép toán phân tích dữ liệu phức tạp (như tính toán trung bình cộng, phân tích thống kê trên hàng tỷ dòng dữ liệu)." Hãy phản biện nhận định này bằng cách chỉ ra giới hạn thiết kế của NiFi.

20. *(An/Ev)* Đánh giá tính khả thi: Một công ty muốn kết nối Apache NiFi để lấy dữ liệu từ các máy cảm biến IoT (tần suất gửi dữ liệu cực cao, khoảng 100,000 sự kiện/giây). Hãy phân tích các điểm nghẽn (bottleneck) có thể xảy ra trên cụm NiFi và đề xuất phương án mở rộng (Scaling) hệ thống.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và ảnh chụp màn hình cấu hình của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 08 môn Big Data với chủ đề "Pipeline xử lý dữ liệu low-code bằng Apache NiFi".
Hình thức kiểm tra trên lớp sẽ là Vẽ luồng xử lý và cấu hình Back Pressure trực tiếp trên NiFi Canvas + Vấn đáp nhóm.

[Dán phần trả lời các câu hỏi và mô tả cấu hình của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Sự thấu hiểu mô hình Flow-Based Programming và cấu trúc của FlowFile (Attributes vs Content).
2. Các bước cấu hình Processor, Connection và Back Pressure có đúng thực tế trên giao diện NiFi không.
3. Khả năng lập luận về cơ chế chịu lỗi (Fault Tolerance) và cách quản lý tài nguyên của NiFi trong các tình huống thực tế.

Cuối cùng, hãy đóng vai Giảng viên để hỏi tôi 1 câu hỏi về cách kết nối và chuyển dữ liệu an toàn từ NiFi sang Hadoop HDFS bằng Processor `PutHDFS` (cần chuẩn bị các file cấu hình gì từ Hadoop).
```
