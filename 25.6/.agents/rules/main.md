---
trigger: always_on
glob:
description: Configuration rules and VPS layout for the active projects in this workspace.
---

# Big Data Workspace & Mini Apps VPS Deployment

## VPS Information
- **IP Address**: `160.30.160.249`
- **SSH Port**: `8686`
- **SSH User**: `root`
- **Lệnh kết nối**: `ssh -i D:/Ai/Sum26/Cang/22.6/khaosatmini/.ssh/vps1_key -p 8686 root@160.30.160.249`

## SSH Key Pair
- **Private Key**: `D:/Ai/Sum26/Cang/22.6/khaosatmini/.ssh/vps1_key`
- **Public Key**: `D:/Ai/Sum26/Cang/22.6/khaosatmini/.ssh/vps1_key.pub`

## Danh sách websites/projects đang hoạt động

### 1. tinhlai.hoiai.net
- **Loại**: python-app (FastAPI + Uvicorn)
- **URL**: `https://tinhlai.hoiai.net`
- **Local path**: `D:/Ai/BD2/25.6/miniapp_tinhlai/`
- **Remote path**: `/var/www/tinhlai.hoiai.net`
- **Virtual Environment**: `/var/www/tinhlai.hoiai.net/venv`
- **Systemd Service**: `/etc/systemd/system/tinhlai.service` (Port 8001)
- **Nginx config**: `/etc/nginx/sites-available/tinhlai.hoiai.net`
- **SSL**: ✅ Let's Encrypt
  - Certificate: `/etc/letsencrypt/live/tinhlai.hoiai.net/fullchain.pem`
  - Key: `/etc/letsencrypt/live/tinhlai.hoiai.net/privkey.pem`
- **Logs**:
  - Access: `/var/log/nginx/tinhlai.hoiai.net.access.log`
  - Error: `/var/log/nginx/tinhlai.hoiai.net.error.log`

---

## Quy tắc Deploy
- Khi thực hiện thay đổi mã nguồn tại local, deploy file tương ứng lên VPS qua lệnh `scp` (loại trừ venv/):
  - Sửa backend: `scp -i D:/Ai/Sum26/Cang/22.6/khaosatmini/.ssh/vps1_key -P 8686 app.py root@160.30.160.249:/var/www/tinhlai.hoiai.net/`
  - Sửa frontend: `scp -i D:/Ai/Sum26/Cang/22.6/khaosatmini/.ssh/vps1_key -P 8686 static/* root@160.30.160.249:/var/www/tinhlai.hoiai.net/static/`
- Khởi động lại service sau khi deploy:
  - `ssh -i D:/Ai/Sum26/Cang/22.6/khaosatmini/.ssh/vps1_key -p 8686 root@160.30.160.249 'systemctl restart tinhlai'`
