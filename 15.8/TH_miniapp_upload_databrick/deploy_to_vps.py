"""
Script tự động Deploy Databricks Audio Auto-Uploader lên VPS
Domain: autoupload.hoiai.net
VPS IP: 160.30.160.249 (Port 8686)
"""

import os
import sys
import io
import time
import paramiko

# Khắc phục lỗi font Windows console
if sys.platform.startswith('win'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# ============= CẤU HÌNH VPS =============
VPS_HOST = "160.30.160.249"
VPS_PORT = 8686
VPS_USER = "root"
VPS_PASS = ":2Tu^:Kv"

DOMAIN = "autoupload.hoiai.net"
APP_DIR = f"/var/www/{DOMAIN}"
SERVICE_NAME = "autoupload-miniapp"
LOCAL_DIR = os.path.dirname(os.path.abspath(__file__))
# ========================================

def get_password():
    global VPS_PASS
    if not VPS_PASS:
        if len(sys.argv) > 1:
            VPS_PASS = sys.argv[1]
        else:
            import getpass
            VPS_PASS = getpass.getpass(f"Nhập mật khẩu SSH root cho VPS ({VPS_HOST}:{VPS_PORT}): ")
    return VPS_PASS

def ssh_connect():
    password = get_password()
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    print(f"📡 Đang kết nối tới VPS {VPS_HOST}:{VPS_PORT}...")
    client.connect(VPS_HOST, port=VPS_PORT, username=VPS_USER, password=password, timeout=30)
    print("✅ Kết nối SSH thành công!\n")
    return client

def run_cmd(client, cmd, timeout=120, show=True):
    if show:
        print(f"▶ {cmd[:90]}{'...' if len(cmd) > 90 else ''}")
    stdin, stdout, stderr = client.exec_command(cmd, timeout=timeout)
    out = stdout.read().decode('utf-8', errors='replace').strip()
    err = stderr.read().decode('utf-8', errors='replace').strip()
    if out and show:
        print(f"  ✓ {out[:300]}")
    if err and show and "warning" not in err.lower() and "notice" not in err.lower():
        print(f"  ⚠ {err[:300]}")
    return out, err

def deploy():
    print("=" * 65)
    print(f"🚀 BẮT ĐẦU TRIỂN KHAI ỨNG DỤNG LÊN: https://{DOMAIN}")
    print("=" * 65)

    client = ssh_connect()

    # Bước 1: Tạo thư mục ứng dụng trên VPS
    print("\n[Bước 1/6] Chuẩn bị thư mục ứng dụng trên VPS...")
    run_cmd(client, f"mkdir -p {APP_DIR}/static")
    run_cmd(client, f"chown -R root:www-data {APP_DIR}")
    run_cmd(client, f"chmod -R 775 {APP_DIR}")

    # Bước 2: Upload mã nguồn qua SFTP
    print("\n[Bước 2/6] Đang tải mã nguồn lên VPS...")
    sftp = client.open_sftp()
    
    files_to_upload = [
        "app.py",
        "core_uploader.py",
        "database.py",
        "config.json",
        "requirements.txt"
    ]

    for fname in files_to_upload:
        local_path = os.path.join(LOCAL_DIR, fname)
        if os.path.exists(local_path):
            remote_path = f"{APP_DIR}/{fname}"
            sftp.put(local_path, remote_path)
            print(f"  📤 Đã tải: {fname}")

    # Upload static folder
    local_static = os.path.join(LOCAL_DIR, "static")
    if os.path.exists(local_static):
        for sfile in os.listdir(local_static):
            lpath = os.path.join(local_static, sfile)
            rpath = f"{APP_DIR}/static/{sfile}"
            sftp.put(lpath, rpath)
            print(f"  📤 Đã tải: static/{sfile}")

    sftp.close()

    # Bước 3: Cài đặt môi trường ảo Python và thư viện
    print("\n[Bước 3/6] Thiết lập Python Virtual Environment & Cài thư viện...")
    run_cmd(client, f"python3 -m venv {APP_DIR}/venv")
    run_cmd(client, f"{APP_DIR}/venv/bin/pip install --upgrade pip")
    run_cmd(client, f"{APP_DIR}/venv/bin/pip install -r {APP_DIR}/requirements.txt")

    # Bước 4: Cấu hình Systemd Service
    print("\n[Bước 4/6] Cấu hình Dịch vụ Hệ thống (Systemd Daemon)...")
    service_content = f"""[Unit]
Description=Databricks Audio Auto-Uploader MiniApp
After=network.target

[Service]
User=root
WorkingDirectory={APP_DIR}
ExecStart={APP_DIR}/venv/bin/uvicorn app:app --host 127.0.0.1 --port 8765
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
"""
    run_cmd(client, f"cat << 'EOF' > /etc/systemd/system/{SERVICE_NAME}.service\n{service_content}\nEOF")
    run_cmd(client, "systemctl daemon-reload")
    run_cmd(client, f"systemctl enable {SERVICE_NAME}")
    run_cmd(client, f"systemctl restart {SERVICE_NAME}")
    run_cmd(client, f"systemctl status {SERVICE_NAME} --no-pager")

    # Bước 5: Cấu hình Nginx Reverse Proxy
    print("\n[Bước 5/6] Cấu hình Nginx Reverse Proxy...")
    nginx_conf = f"""server {{
    listen 80;
    listen [::]:80;
    server_name {DOMAIN};

    location / {{
        proxy_pass http://127.0.0.1:8765;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
        client_max_body_size 500M;
    }}

    access_log /var/log/nginx/{DOMAIN}.access.log;
    error_log /var/log/nginx/{DOMAIN}.error.log;
}}
"""
    run_cmd(client, f"cat << 'EOF' > /etc/nginx/sites-available/{DOMAIN}\n{nginx_conf}\nEOF")
    run_cmd(client, f"ln -sf /etc/nginx/sites-available/{DOMAIN} /etc/nginx/sites-enabled/")
    run_cmd(client, "nginx -t")
    run_cmd(client, "systemctl reload nginx")

    # Bước 6: Cài đặt SSL Let's Encrypt HTTPS
    print("\n[Bước 6/6] Kích hoạt chứng chỉ bảo mật SSL (HTTPS)...")
    run_cmd(client, f"certbot --nginx -d {DOMAIN} --non-interactive --agree-tos --email admin@{DOMAIN} --redirect")
    run_cmd(client, "systemctl reload nginx")

    print("\n" + "=" * 65)
    print(f"🎉 TRIỂN KHAI THÀNH CÔNG!")
    print(f"🌐 Truy cập ứng dụng tại: https://{DOMAIN}")
    print("=" * 65)

    client.close()

if __name__ == "__main__":
    deploy()
