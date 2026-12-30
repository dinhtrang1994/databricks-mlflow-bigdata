import os
import sys
import time
import re
import socket
import urllib.request
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
CLOUDFLARED_EXE = os.path.join(CURRENT_DIR, "cloudflared.exe")
URL_FILE = os.path.join(CURRENT_DIR, "online_url.txt")
PUBLIC_LINK_FILE = os.path.join(PROJECT_ROOT, "LINK_DASHBOARD_ONLINE.txt")

def is_port_in_use(port=8000):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

def download_cloudflared():
    if os.path.exists(CLOUDFLARED_EXE) and os.path.getsize(CLOUDFLARED_EXE) > 20000000:
        print("[OK] Đã có sẵn cloudflared.exe trên máy.")
        return

    url = "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe"
    print("[*] Đang tải Cloudflare Tunnel binary (cloudflared.exe)... Vui lòng đợi trong giây lát...")
    
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp:
        total_size = int(resp.headers.get('Content-Length', 0))
        downloaded = 0
        chunk_size = 1024 * 1024  # 1MB
        with open(CLOUDFLARED_EXE, "wb") as f:
            while True:
                chunk = resp.read(chunk_size)
                if not chunk:
                    break
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    pct = (downloaded / total_size) * 100
                    print(f" -> Đã tải: {downloaded / 1024 / 1024:.1f} MB / {total_size / 1024 / 1024:.1f} MB ({pct:.1f}%)", end="\r")
    print(f"\n[OK] Tải thành công cloudflared.exe ({os.path.getsize(CLOUDFLARED_EXE) / 1024 / 1024:.1f} MB)!")

def start_backend_if_needed():
    if is_port_in_use(8000):
        print("[OK] Máy chủ FastAPI Backend đã đang chạy tại cổng 8000.")
        return None
    
    print("[*] Đang khởi chạy máy chủ FastAPI Backend (app.py) trên cổng 8000...")
    backend_proc = subprocess.Popen(
        [sys.executable, "app.py"],
        cwd=CURRENT_DIR,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding='utf-8'
    )
    
    # Chờ cổng 8000 sẵn sàng
    for _ in range(30):
        time.sleep(0.5)
        if is_port_in_use(8000):
            print("[OK] Backend FastAPI đã sẵn sàng tại http://127.0.0.1:8000!")
            return backend_proc
            
    print("[WARN] Chưa thấy cổng 8000 phản hồi, tiếp tục thử mở tunnel...")
    return backend_proc

def run_tunnel():
    download_cloudflared()
    backend_proc = start_backend_if_needed()
    
    print("[*] Đang khởi tạo đường truyền Cloudflare Tunnel bảo mật HTTPS...")
    tunnel_cmd = [CLOUDFLARED_EXE, "tunnel", "--url", "http://127.0.0.1:8000", "--no-autoupdate"]
    
    tunnel_proc = subprocess.Popen(
        tunnel_cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8',
        bufsize=1
    )
    
    online_url = None
    start_time = time.time()
    
    # Bắt link trycloudflare.com từ stderr của cloudflared
    while time.time() - start_time < 30:
        line = tunnel_proc.stderr.readline()
        if not line:
            time.sleep(0.2)
            continue
            
        match = re.search(r"https://[a-zA-Z0-9-]+\.trycloudflare\.com", line)
        if match:
            online_url = match.group(0)
            break
            
    if online_url:
        print("\n" + "="*70)
        print("  🎉 MÁY CHỦ DASHBOARD ĐÃ ĐƯỢC MỞ ONLINE THÀNH CÔNG CHO MỌI NGƯỜI!")
        print("="*70)
        print(f"👉 LINK TRUY CẬP ONLINE TOÀN CẦU (HTTPS):")
        print(f"   {online_url}")
        print("="*70)
        print("• Bất kỳ ai ở bất kỳ đâu cũng có thể bấm vào link này trên điện thoại/máy tính để xem.")
        print("• Không cần cài đặt bất cứ phần mềm nào, bảo mật mã hóa SSL 100%.")
        print("="*70 + "\n")
        
        with open(URL_FILE, "w", encoding="utf-8") as f:
            f.write(online_url)
            
        with open(PUBLIC_LINK_FILE, "w", encoding="utf-8") as f:
            f.write(f"LINK DASHBOARD ONLINE (SAMSUNG SCM CONTROL TOWER):\n{online_url}\n")
    else:
        print("[!] Không tìm thấy URL Cloudflare trong thời gian quy định.")
        
    try:
        while True:
            time.sleep(2)
            if tunnel_proc.poll() is not None:
                print("[!] Tunnel process đã kết thúc.")
                break
    except KeyboardInterrupt:
        print("\n[*] Đang tắt máy chủ tunnel...")
    finally:
        tunnel_proc.terminate()
        if backend_proc:
            backend_proc.terminate()

if __name__ == "__main__":
    run_tunnel()
