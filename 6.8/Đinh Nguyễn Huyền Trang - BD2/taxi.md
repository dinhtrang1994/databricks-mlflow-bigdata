# Bộ dữ liệu NYC Taxi

Bộ dữ liệu NYC Taxi (`samples.nyctaxi.trips`) là một bộ dữ liệu mẫu được Databricks cung cấp sẵn trong workspace để phục vụ mục đích demo và thử nghiệm.

---

## 1. Tổng quan

Bộ dữ liệu này chứa thông tin về các chuyến đi taxi tại New York City với các thông số chính:

- **Tổng số chuyến đi:** 21,932 chuyến
- **Khoảng thời gian:** Từ ngày 01 tháng 01 năm 2016 đến ngày 29 tháng 02 năm 2016 (2 tháng)
- **Quãng đường trung bình:** 2.85 dặm/chuyến
- **Giá cước trung bình:** $12.35/chuyến

---

## 2. Cấu trúc dữ liệu

Bảng bao gồm 6 cột chính:

1. `tpep_pickup_datetime` *(timestamp)* - Thời gian đón khách
2. `tpep_dropoff_datetime` *(timestamp)* - Thời gian trả khách
3. `trip_distance` *(double)* - Quãng đường di chuyển (dặm)
4. `fare_amount` *(double)* - Giá cước ($)
5. `pickup_zip` *(int)* - Mã bưu điện điểm đón
6. `dropoff_zip` *(int)* - Mã bưu điện điểm trả

---

## 3. Dữ liệu mẫu

| STT | tpep_pickup_datetime | tpep_dropoff_datetime | trip_distance | fare_amount |
| :---: | :--- | :--- | :---: | :---: |
| **1** | 2016-02-13T21:47:53.000+00:00 | 2016-02-13T21:57:15.000+00:00 | 1.40 | $8.00 |
| **2** | 2016-02-13T18:29:09.000+00:00 | 2016-02-13T18:37:23.000+00:00 | 1.31 | $7.50 |
| **3** | 2016-02-06T19:40:58.000+00:00 | 2016-02-06T19:52:32.000+00:00 | 1.80 | $9.50 |
| **4** | 2016-02-12T19:06:43.000+00:00 | 2016-02-12T19:20:54.000+00:00 | 2.30 | $11.50 |
| **5** | 2016-02-23T10:27:56.000+00:00 | 2016-02-23T10:58:33.000+00:00 | 2.60 | $18.50 |

---

## 4. Lưu ý quan trọng

> ⚠️ **Lưu ý:** Đây là dữ liệu mẫu (*sample data*) trong catalog `samples` chỉ dùng cho mục đích demo và học tập. Nó không phản ánh dữ liệu thực tế của workspace này và không nên được sử dụng để trả lời các câu hỏi phân tích nghiệp vụ thực tế.

**Bạn có thể sử dụng bộ dữ liệu này để:**
- Thực hành viết SQL queries
- Thử nghiệm các phân tích dữ liệu
- Tạo dashboard và visualization mẫu
- Học cách sử dụng các tính năng của Databricks
