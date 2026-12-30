# 🎵 Hướng Dẫn Cài Đặt Audio Auto-Uploader

## 📋 Yêu Cầu Hệ Thống
- **Windows 10/11**
- **Python 3.8+** (tải tại https://www.python.org/downloads/)
- **Personal Access Token** từ Databricks

## 🚀 Các Bước Cài Đặt

### Bước 1: Lấy Personal Access Token

1. Vào Databricks workspace: `https://dbc-7229f336-5d30.cloud.databricks.com`
2. Click vào **avatar/tên** (góc trên phải) → **Settings**
3. Vào tab **Developer** → **Access tokens**
4. Click **Generate new token**
   - Name: `Audio Uploader`
   - Lifetime: 90 days (hoặc theo nhu cầu)
5. **Copy token và lưu lại** (chỉ hiện 1 lần!)

### Bước 2: Cài Đặt Python & Thư Viện

1. **Cài Python:**
   - Tải Python từ https://www.python.org/downloads/
   - Tick "Add Python to PATH" khi cài
   - Verify: Mở Command Prompt, gõ `python --version`

2. **Cài thư viện requests:**
   ```cmd
   pip install requests
   ```

### Bước 3: Tải Script Về Máy

1. Download file `audio_auto_uploader.py` từ workspace này về máy
2. Lưu vào thư mục dễ nhớ, ví dụ: `C:\AudioUploader\`

### Bước 4: Cấu Hình Script

1. Mở file `audio_auto_uploader.py` bằng Notepad hoặc VS Code
2. Tìm phần **CẤU HÌNH** ở đầu file
3. Thay đổi:
   ```python
   DATABRICKS_TOKEN = "YOUR_PERSONAL_ACCESS_TOKEN_HERE"
   ```
   Thành:
   ```python
   DATABRICKS_TOKEN = "dapi1234567890abcdef..."  # Token bạn vừa copy
   ```
4. **Lưu file**

### Bước 5: Test Chạy Thử

1. Mở Command Prompt
2. Di chuyển đến thư mục chứa script:
   ```cmd
   cd C:\AudioUploader
   ```
3. Chạy script:
   ```cmd
   python audio_auto_uploader.py
   ```
4. Kiểm tra xem có upload thành công không

### Bước 6: Setup Tự Động Chạy Mỗi 24 Giờ (Windows Task Scheduler)

#### Cách 1: Dùng GUI

1. **Mở Task Scheduler:**
   - Nhấn `Win + R`, gõ `taskschd.msc`, Enter

2. **Tạo Task mới:**
   - Click **Create Basic Task...** (bên phải)
   - Name: `Audio Auto Upload`
   - Description: `Tự động upload file MP3 lên Databricks mỗi 24 giờ`
   - Click **Next**

3. **Trigger (Khi nào chạy):**
   - Chọn **Daily** → Next
   - Start: Chọn ngày bắt đầu và giờ (vd: 2:00 AM)
   - Recur every: `1` days
   - Click **Next**

4. **Action (Làm gì):**
   - Chọn **Start a program** → Next
   - Program/script: `python` (hoặc `C:\Python311\python.exe`)
   - Add arguments: `audio_auto_uploader.py`
   - Start in: `C:\AudioUploader` (thư mục chứa script)
   - Click **Next** → **Finish**

5. **Cài đặt nâng cao (Optional):**
   - Right-click task vừa tạo → **Properties**
   - Tab **General**: Tick "Run whether user is logged on or not"
   - Tab **Settings**: 
     - Tick "Allow task to be run on demand"
     - Tick "Run task as soon as possible after a scheduled start is missed"
   - Click **OK**

#### Cách 2: Dùng Command Line

Mở Command Prompt **as Administrator**, chạy lệnh:

```cmd
schtasks /create /tn "Audio Auto Upload" /tr "python C:\AudioUploader\audio_auto_uploader.py" /sc daily /st 02:00 /f
```

**Giải thích:**
- `/tn`: Tên task
- `/tr`: Lệnh chạy
- `/sc daily`: Chạy hàng ngày
- `/st 02:00`: Chạy lúc 2 giờ sáng
- `/f`: Force tạo (ghi đè nếu đã tồn tại)

### Bước 7: Kiểm Tra Task

1. Trong Task Scheduler, tìm task `Audio Auto Upload`
2. Right-click → **Run** để test
3. Xem log trong file `upload_log.txt` (cùng thư mục với script)

## 📂 Cấu Trúc Thư Mục

Sau khi setup, thư mục `C:\AudioUploader\` sẽ có:
```
C:\AudioUploader\
├── audio_auto_uploader.py    # Script chính
├── upload_log.txt             # Log các lần upload
├── uploaded_files.json        # Track file đã upload
└── HUONG_DAN_CAI_DAT.md      # File này
```

## 📊 Cách Hoạt Động

1. **Scan folder**: Script quét `D:\Ai\BD2\15.8\TH_miniapp_upload_databrick`
2. **Detect changes**: Chỉ upload file mới hoặc file đã thay đổi
3. **Upload**: Gửi file lên `/Volumes/audio/default/audio_files`
4. **Track**: Lưu danh sách file đã upload vào `uploaded_files.json`
5. **Log**: Ghi lại kết quả vào `upload_log.txt`

## 🔧 Troubleshooting

### Lỗi: "DATABRICKS_TOKEN không hợp lệ"
- Kiểm tra lại token đã paste đúng chưa
- Token có thể đã hết hạn → tạo token mới

### Lỗi: "Không tìm thấy folder"
- Kiểm tra đường dẫn `LOCAL_FOLDER` trong script
- Đảm bảo folder `D:\Ai\BD2\15.8\TH_miniapp_upload_databrick` tồn tại

### Task không chạy
- Mở Task Scheduler → check "Last Run Result"
- Xem log trong `upload_log.txt`
- Thử chạy thủ công: `python audio_auto_uploader.py`

### Upload chậm
- File lớn sẽ mất thời gian
- Timeout mặc định: 300 giây (5 phút/file)
- Có thể tăng `timeout` trong code nếu cần

## 📝 Thay Đổi Cấu Hình

Muốn thay đổi:
- **Thời gian chạy**: Sửa trong Task Scheduler
- **Folder nguồn**: Sửa `LOCAL_FOLDER` trong script
- **Volume đích**: Sửa `VOLUME_PATH` trong script
- **Loại file**: Sửa `FILE_EXTENSIONS` (vd: thêm `.wav`, `.flac`)

## 💡 Mẹo

- **Xem log realtime**: `tail -f upload_log.txt` (nếu có Git Bash)
- **Chạy ngay**: Right-click task → **Run**
- **Tắt tạm thời**: Right-click task → **Disable**
- **Backup token**: Lưu token ở nơi an toàn (password manager)

## 🆘 Hỗ Trợ

Nếu gặp vấn đề:
1. Kiểm tra `upload_log.txt`
2. Chạy thử bằng tay: `python audio_auto_uploader.py`
3. Kiểm tra network/firewall
4. Verify token còn hiệu lực

---

**Chúc bạn sử dụng thành công! 🎉**