import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
import shutil
import subprocess

def get_disk_info():
    disks = []
    # Kiểm tra các ổ đĩa phổ biến C, D
    for drive in ['C:\\', 'D:\\']:
        if os.path.exists(drive):
            try:
                total, used, free = shutil.disk_usage(drive)
                disks.append({
                    'drive': drive,
                    'total_gb': total / (1024**3),
                    'used_gb': used / (1024**3),
                    'free_gb': free / (1024**3)
                })
            except Exception:
                pass
    return disks

def print_disk_info(title):
    print("=" * 60)
    print(title)
    for d in get_disk_info():
        print(f"  * Ổ {d['drive']} - Tổng: {d['total_gb']:.2f} GB | Đã dùng: {d['used_gb']:.2f} GB | Còn trống: {d['free_gb']:.2f} GB")
    print("=" * 60)

def clean_temp_directory(temp_path):
    print(f"\n[1/3] Đang dọn dẹp thư mục tạm (%TEMP%): {temp_path}")
    deleted_files = 0
    deleted_bytes = 0
    skipped_files = 0
    
    if not os.path.exists(temp_path):
        print("  -> Thư mục tạm không tồn tại.")
        return 0, 0
        
    for root, dirs, files in os.walk(temp_path, topdown=False):
        for name in files:
            file_path = os.path.join(root, name)
            try:
                size = os.path.getsize(file_path)
                os.remove(file_path)
                deleted_bytes += size
                deleted_files += 1
            except Exception:
                skipped_files += 1
                
        for name in dirs:
            dir_path = os.path.join(root, name)
            try:
                os.rmdir(dir_path)
            except Exception:
                pass
                
    mb_cleaned = deleted_bytes / (1024 * 1024)
    print(f"  -> Đã xóa thành công: {deleted_files} file rác tạm thời ({mb_cleaned:.2f} MB).")
    print(f"  -> Đã bỏ qua an toàn: {skipped_files} file (do đang được ứng dụng/Windows sử dụng).")
    return deleted_files, deleted_bytes

def clean_pip_cache():
    print("\n[2/3] Đang dọn dẹp bộ nhớ đệm thư viện Python (pip cache)...")
    try:
        res = subprocess.run(['pip', 'cache', 'purge'], capture_output=True, text=True)
        out = res.stdout.strip()
        if "Files removed:" in out:
            print(f"  -> Kết quả pip: {out}")
        else:
            print("  -> Bộ đệm pip đã sạch hoặc không có file rác.")
    except Exception as e:
        print(f"  -> Bỏ qua pip cache ({e})")

def clean_local_pycache(current_dir):
    print(f"\n[3/3] Đang quét dọn các file __pycache__ tại thư mục làm việc: {current_dir}")
    count = 0
    for root, dirs, files in os.walk(current_dir):
        if '__pycache__' in dirs:
            pycache_path = os.path.join(root, '__pycache__')
            try:
                shutil.rmtree(pycache_path)
                count += 1
            except Exception:
                pass
    print(f"  -> Đã xóa {count} thư mục __pycache__ biên dịch tạm thời.")

if __name__ == "__main__":
    print_disk_info("TÌNH TRẠNG BỘ NHỚ TRƯỚC KHI DỌN DẸP:")
    
    # 1. Dọn User Temp
    user_temp = os.environ.get('TEMP')
    total_cleaned_bytes = 0
    if user_temp:
        _, cleaned_b = clean_temp_directory(user_temp)
        total_cleaned_bytes += cleaned_b
        
    # 2. Dọn Pip Cache
    clean_pip_cache()
    
    # 3. Dọn pycache trong thư mục làm việc
    clean_local_pycache(os.getcwd())
    
    print_disk_info("TÌNH TRẠNG BỘ NHỚ SAU KHI DỌN DẸP:")
    print(f"TỔNG KẾT: Đã giải phóng an toàn ~{total_cleaned_bytes / (1024*1024):.2f} MB dữ liệu rác tạm thời!")
