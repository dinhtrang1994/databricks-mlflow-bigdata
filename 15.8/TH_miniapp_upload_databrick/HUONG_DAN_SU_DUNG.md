# 📘 HƯỚNG DẪN SỬ DỤNG: DATABRICKS AUDIO AUTO-UPLOADER

---

## 📌 1. TỔNG QUAN HỆ THỐNG

**Databricks Audio Auto-Uploader** là giải pháp Mini App toàn diện giúp tự động hóa 100% quá trình quét và đồng bộ các tệp tin âm thanh (`.mp3`, `.wav`, `.m4a`, `.flac`, `.ogg`, `.aac`) từ máy tính cá nhân lên **Databricks Unity Catalog Volume** thông qua REST API bảo mật.

### 🌐 Thông tin môi trường:
* **Hệ thống Web Trực tuyến (VPS):** [https://autoupload.hoiai.net](https://autoupload.hoiai.net)
* **Hệ thống Web Cục bộ (Localhost):** `http://127.0.0.1:8765`
* **Databricks Workspace:** `https://dbc-7229f336-5d30.cloud.databricks.com`
* **Đích đến Databricks Volume:** `/Volumes/audio/default/audio_files`

---

## 🚀 2. HƯỚNG DẪN 3 CÁCH THAO TÁC TỰ ĐỘNG UPLOAD DỮ LIỆU

---

### ✅ CÁCH 1: Tự động chạy ngầm 24/7 bằng Windows Task Scheduler (Khuyên Dùng)
*Đây là cách tiện lợi nhất: Bạn chỉ cần bỏ file âm thanh vào thư mục, máy tính sẽ tự động quét và tải lên Databricks mỗi ngày mà không cần mở bất kỳ phần mềm nào.*

1. Mở thư mục: `D:\Ai\BD2\15.8\TH_miniapp_upload_databrick\`
2. Nhấp chuột phải vào file **`setup_windows_scheduler.bat`** &rarr; Chọn **Run as administrator**.
3. Màn hình thông báo `✅ ĐÃ TẠO TASK SCHEDULER THÀNH CÔNG!` xuất hiện.
4. **Từ nay về sau:** Đúng **02:00 AM** mỗi ngày, Windows sẽ tự động kích hoạt tiến trình quét và chỉ tải lên các file âm thanh mới hoặc file có thay đổi (chống tải trùng lặp).

---

### ✅ CÁCH 2: Sử dụng Giao diện Web Mini App (Trực quan, Hiện đại)
*Thích hợp khi bạn muốn theo dõi tiến độ tải lên trực tiếp, xem thống kê dung lượng và nhật ký thời gian thực.*

1. **Khởi động:** Click đúp vào file **`run_web_miniapp.bat`** (hoặc truy cập `https://autoupload.hoiai.net`).
2. Trình duyệt tự động mở giao diện điều khiển với 4 thẻ KPI thống kê.
3. **Thao tác tải lên:**
   - Bấm nút **"⚡ Upload Tất Cả File Chờ"** để đồng bộ toàn bộ file trong thư mục.
   - Hoặc bấm nút **"Upload"** tại từng dòng file bạn muốn.
4. **Bật Auto-Sync trên Web:**
   - Tại góc trên bên phải, gạt công tắc **"Tự động chạy (Auto-Sync)"** sang màu xanh. 
   - Ứng dụng sẽ tự động quét và đồng bộ ngầm định kỳ (mặc định mỗi 60 phút).

---

### ✅ CÁCH 3: Sử dụng Phần mềm Desktop (Tkinter Native App)
*Dành cho người thích giao diện cửa sổ phần mềm máy tính truyền thống.*

1. Click đúp vào file **`run_desktop_gui.bat`**.
2. Cửa sổ ứng dụng **Databricks Audio Auto-Uploader** xuất hiện.
3. Bấm **"Chọn Thư Mục..."** để trỏ tới folder âm thanh cần đồng bộ.
4. Bấm **"⚡ Upload Tất Cả"** hoặc nhấp đúp chuột vào bất kỳ file nào trong danh sách để tải lên ngay lập tức.

---

## 🔑 3. HƯỚNG DẪN CẤU HÌNH & LẤY TOKEN DATABRICKS

Nếu cần thay đổi hoặc cấp lại Token Databricks mới:

1. Đăng nhập vào workspace: `https://dbc-7229f336-5d30.cloud.databricks.com`
2. Nhấp vào **Avatar / Tên tài khoản** ở góc trên bên phải &rarr; Chọn **Settings**.
3. Vào mục **Developer** &rarr; Chọn **Access tokens**.
4. Bấm **Generate new token**, đặt tên (ví dụ: `Audio Uploader`) &rarr; Bấm **Generate**.
5. **Copy mã token** (dạng `dapia...`) và dán vào tab **Cấu Hình Databricks** trên MiniApp &rarr; Bấm **Lưu Cấu Hình**.

---

## 📊 4. CÁCH TRUY VẤN DỮ LIỆU ĐÃ UPLOAD TRÊN DATABRICKS NOTEBOOK

Sau khi file được upload lên Volume, bạn có thể dễ dàng đọc và phân tích dữ liệu âm thanh trong Databricks Notebook bằng đoạn mã Python sau:

```python
# 1. Liệt kê toàn bộ file âm thanh trong Volume
import os

volume_path = "/Volumes/audio/default/audio_files"
audio_files = os.listdir(volume_path)

print(f"Tổng số file âm thanh đã nhận: {len(audio_files)}")
for f in audio_files[:10]:
    file_size_mb = os.path.getsize(os.path.join(volume_path, f)) / (1024 * 1024)
    print(f" - {f} ({file_size_mb:.2f} MB)")
```

Hoặc đọc dạng DataFrame bằng PySpark:
```python
# 2. Tạo DataFrame chứa đường dẫn nhị phân của các file âm thanh
df = spark.read.format("binaryFile").load("/Volumes/audio/default/audio_files/*.mp3")
display(df.select("path", "length", "modificationTime"))
```

---

## 🛠️ 5. XỬ LÝ SỰ CỐ THƯỜNG GẶP (TROUBLESHOOTING)

| Hiện tượng | Nguyên nhân | Cách khắc phục |
| :--- | :--- | :--- |
| **Báo lỗi Mất kết nối / Sai Token** | Token Databricks hết hạn hoặc copy thiếu ký tự | Tạo lại token mới tại mục *Settings > Developer > Access tokens* và lưu lại vào MiniApp. |
| **Không tìm thấy file âm thanh** | Đường dẫn thư mục máy tính chưa đúng | Kiểm tra lại mục `local_folder` trong tab Cấu hình (mặc định: `D:\Ai\BD2\15.8\TH_miniapp_upload_databrick`). |
| **Task Scheduler không chạy** | Chưa cấp quyền Administrator khi setup | Chuột phải vào `setup_windows_scheduler.bat` &rarr; chọn **Run as administrator**. |
| **File đã sửa đổi nhưng không upload** | File trùng kích thước và thời gian | MiniApp tự động phát hiện file đã sửa đổi (status: `MODIFIED`). Bạn có thể bấm nút **Upload lại** bất cứ lúc nào. |

---

## 📁 6. DANH MỤC CÁC TỆP TIN TRONG BỘ CÔNG CỤ

* **`run_web_miniapp.bat`**: Khởi chạy giao diện Web Mini App 1-click.
* **`run_desktop_gui.bat`**: Khởi chạy giao diện Desktop App 1-click.
* **`setup_windows_scheduler.bat`**: Kích hoạt lịch trình chạy tự động 24h trên Windows.
* **`audio_auto_uploader.py`**: Mã nguồn tiến trình đồng bộ dòng lệnh (CLI).
* **`config.json`**: Tệp lưu trữ các tham số hệ thống.
* **`uploader.db`**: Cơ sở dữ liệu SQLite theo dõi lịch sử tránh tải trùng.
* **`deploy_to_vps.py`**: Kịch bản tự động triển khai lên VPS Linux.
