# Bộ dữ liệu thời tiết AccuWeather

Dữ liệu AccuWeather trong workspace của bạn là một bộ dữ liệu mẫu (*sample data*) từ Databricks Marketplace, chứa thông tin thời tiết chi tiết cho 50 thành phố lớn trên toàn cầu trong khoảng thời gian 1 tháng (từ 27/06/2024 đến 12/07/2024).

---

## 1. Cấu trúc dữ liệu

Dữ liệu được tổ chức thành 12 bảng với 3 loại chính:

### 1.1. Dữ liệu lịch sử (Historical)
- `historical_daily_calendar_metric` / `imperial` - Dữ liệu theo ngày
- `historical_daynight_metric` / `imperial` - Dữ liệu theo chu kỳ ngày/đêm (12 giờ)
- `historical_hourly_metric` / `imperial` - Dữ liệu theo giờ

### 1.2. Dữ liệu dự báo (Forecast)
- `forecast_daily_calendar_metric` / `imperial` - Dự báo theo ngày
- `forecast_daynight_metric` / `imperial` - Dự báo theo chu kỳ ngày/đêm
- `forecast_hourly_metric` / `imperial` - Dự báo theo giờ

> *Ghi chú: Mỗi loại đều có 2 phiên bản là **metric** (hệ mét) và **imperial** (hệ Anh - Mỹ).*

---

## 2. Các thông số thời tiết có sẵn

Dữ liệu AccuWeather rất toàn diện với hơn 100 trường dữ liệu, bao gồm các nhóm chính:

- **Thông tin cơ bản:** Tên thành phố, mã quốc gia, tọa độ (latitude, longitude), ngày/giờ.
- **Nhiệt độ (Temperature):** Nhiệt độ trung bình, tối đa, tối thiểu; nhiệt độ điểm sương (*dew point*); chỉ số cảm giác thực (*RealFeel*, *RealFeel Shade*); chỉ số nhiệt (*heat index*); chỉ số gió lạnh (*wind chill*).
- **Lượng mưa & Tuyết:** Lượng mưa tổng cộng và tỷ lệ; lượng tuyết, độ sâu tuyết, độ phủ tuyết; lượng băng; số phút có mưa/tuyết/băng; xác suất và loại mưa.
- **Gió:** Tốc độ gió trung bình, tối đa, tối thiểu; hướng gió; gió giật (*wind gust*).
- **Các chỉ số khác:** Độ ẩm tương đối, áp suất khí quyển, độ che phủ mây (*cloud cover*), tầm nhìn (*visibility*), chỉ số UV, bức xạ mặt trời (*solar irradiance*), chỉ số chất lượng không khí (*trong dữ liệu dự báo*), các chỉ số degree days (*cooling, heating, growing, freezing*).

---

## 3. Ví dụ dữ liệu thực tế

Dưới đây là dữ liệu thời tiết thực tế mẫu của **Hà Nội (Hanoi, VN)** trong 8 ngày đầu tiên:

| STT | city_name | country_code | date | temperature_avg (°C) | temperature_max (°C) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | hanoi | vn | 2024-06-27 | 28.31 | 31.6 |
| **2** | hanoi | vn | 2024-06-28 | 29.99 | 34.0 |
| **3** | hanoi | vn | 2024-06-29 | 31.70 | 36.7 |
| **4** | hanoi | vn | 2024-06-30 | 31.91 | 36.7 |
| **5** | hanoi | vn | 2024-07-01 | 32.14 | 36.5 |
| **6** | hanoi | vn | 2024-07-02 | 31.47 | 35.8 |
| **7** | hanoi | vn | 2024-07-03 | 29.46 | 33.7 |
| **8** | hanoi | vn | 2024-07-04 | 29.59 | 33.7 |

---

## 4. Các thành phố có sẵn

Dữ liệu bao gồm **50 thành phố lớn** trên toàn thế giới như:
Amsterdam, Athens, Baghdad, Bangkok, Beijing, Berlin, Hanoi, Hong Kong, Istanbul, London, New York, Paris, Tokyo, và nhiều thành phố khác.

---

## 5. Ứng dụng thực tế

Theo mô tả từ AccuWeather, dữ liệu này có thể được sử dụng cho:

- **Phân tích rủi ro kinh tế:** Dự đoán tác động đến chuỗi cung ứng, năng suất lao động.
- **Lập kế hoạch năng lượng:** Dự báo nhu cầu năng lượng cho điện gió, mặt trời, thủy điện.
- **Dự báo doanh thu:** Phân tích hành vi người tiêu dùng dựa trên yếu tố thời tiết.
- **Quảng cáo theo thời tiết:** Tối ưu hóa các chiến dịch marketing mục tiêu.

---

## 6. Lưu ý quan trọng

> ⚠️ **Lưu ý:** Đây là dữ liệu mẫu (*sample data*) chỉ dùng để khám phá và demo, không phải dữ liệu production đầy đủ. Bộ dữ liệu đầy đủ của AccuWeather có nhiều thuộc tính và phạm vi thời gian rộng hơn, có thể truy cập qua Databricks Marketplace (`samples.accuweather.historical_daily_calendar_metric`).
