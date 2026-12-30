# 🎵 Databricks Audio Auto-Uploader MiniApp

Ứng dụng Mini App hoàn chỉnh hỗ trợ tự động quét và đồng bộ các tệp tin âm thanh (`.mp3`, `.wav`, `.m4a`, `.flac`, `.ogg`, `.aac`) từ máy tính lên **Databricks Unity Catalog Volume** thông qua REST API.

---

## 🌟 CÁC TÍNH NĂNG NỔI BẬT

1. **Giao Diện Web Mini App (FastAPI + HTML5/CSS3/JS Glassmorphism)**:
   - Giao diện Dark Mode sang trọng, hiển thị trực quan các KPI trạng thái.
   - Bảng quản lý file âm thanh cục bộ kèm trạng thái (Đã đồng bộ, Chưa tải lên, Đã sửa đổi).
   - Thanh tiến trình (Progress Bar) tải lên thời gian thực.
   - Nhật ký hệ thống (Live Terminal Stream) có chức năng Copy và Xóa logs.
   - Cần gạt bật/tắt chế độ tự động đồng bộ (Auto-Sync) ngầm.

2. **Giao Diện Desktop Máy Tính (Tkinter Native App)**:
   - Chạy độc lập dưới dạng phần mềm cửa sổ Windows không cần mở trình duyệt.
   - Hỗ trợ chọn thư mục qua hộp thoại Browse Folder, quét file tức thì.

3. **Cơ Chế Quản Lý Dữ Liệu Chuyên Nghiệp (SQLite WAL Mode)**:
   - Tự động ghi nhớ các file đã tải lên kèm kích thước, thời gian sửa đổi (mtime) để tránh upload trùng lặp.
   - Không bị mất dữ liệu khi tắt mở lại ứng dụng.

4. **Tự Động Hóa 24/7 (Windows Task Scheduler)**:
   - Tích hợp sẵn file batch 1-click để tạo lịch trình tự động quét và upload mỗi ngày vào 2:00 AM.

---

## 📂 CẤU TRÚC THƯ MỤC MINIAPP

```text
TH_miniapp_upload_databrick/
├── app.py                      # Backend Web Server (FastAPI / REST API)
├── core_uploader.py            # Engine lõi kết nối Databricks REST API
├── database.py                 # Quản lý cơ sở dữ liệu SQLite (uploader.db)
├── gui_app.py                  # Giao diện Desktop Tkinter
├── audio_auto_uploader.py      # Script chạy dòng lệnh (CLI / Task Scheduler)
├── config.json                 # Tệp lưu cấu hình Host, Token, Folder
├── run_web_miniapp.bat         # 🚀 1-Click mở Web Mini App (http://127.0.0.1:8765)
├── run_desktop_gui.bat         # 🖥️ 1-Click mở Desktop GUI App
├── setup_windows_scheduler.bat # ⏰ 1-Click tạo Task Scheduler chạy tự động 24h
├── requirements.txt            # Thư viện phụ thuộc
├── static/                     # Giao diện Frontend Web
│   ├── index.html
│   ├── style.css
│   └── app.js
└── HUONG_DAN_CAI_DAT.md        # Hướng dẫn chi tiết từng bước
```

---

## 🚀 HƯỚNG DẪN SỬ DỤNG NHANH

### Cách 1: Sử dụng Giao diện Web Mini App (Khuyên dùng)
1. Click đúp vào file **`run_web_miniapp.bat`**.
2. Trình duyệt sẽ tự động mở trang quản trị tại: `http://127.0.0.1:8765`.
3. Vào tab **Cấu Hình Databricks**, nhập Personal Access Token (`dapi...`) của bạn và bấm **Lưu Cấu Hình**.
4. Bấm **Upload Tất Cả File Chờ** hoặc gạt công tắc **Auto-Sync** để hệ thống tự động đồng bộ.

### Cách 2: Sử dụng Giao diện Desktop Máy Tính (Tkinter)
1. Click đúp vào file **`run_desktop_gui.bat`**.
2. Cửa sổ phần mềm sẽ xuất hiện, cho phép bạn chọn folder và quản lý upload trực tiếp.

### Cách 3: Chạy Tự Động Định Kỳ 24h (Windows Task Scheduler)
1. Click chuột phải vào file **`setup_windows_scheduler.bat`** &rarr; Chọn **Run as Administrator**.
2. Hệ thống sẽ tự động đăng ký tác vụ chạy ngầm lúc **02:00 AM** hàng ngày.

---

## 🔑 HƯỚNG DẪN LẤY DATABRICKS TOKEN
1. Truy cập workspace Databricks của bạn (ví dụ: `https://dbc-7229f336-5d30.cloud.databricks.com`).
2. Nhấp vào tên/avatar ở góc trên bên phải &rarr; **Settings**.
3. Chọn mục **Developer** &rarr; **Access tokens** &rarr; Bấm **Generate new token**.
4. Copy token và dán vào phần cấu hình của MiniApp.
