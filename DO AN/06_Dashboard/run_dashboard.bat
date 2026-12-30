@echo off
title Samsung SCM AI Dashboard Server (Local Mini App)
chcp 65001 >nul
cls

echo =======================================================================
echo   SAMSUNG GLOBAL SCM - LATE DELIVERY RISK ANALYTICS DASHBOARD
echo   Đồ Án Cuối Khóa Big Data & AI • Khóa học BigData UFM_BD2
echo   Giảng viên hướng dẫn: Thầy Trần Mạnh Tường
echo   Sinh viên thực hiện:  Đinh Nguyễn Huyền Trang (MSSV: 2403700115)
echo =======================================================================
echo.
echo [*] Đang khởi động máy chủ FastAPI Backend và mở Trình duyệt Web...
echo [*] CSDL SQLite Local: scm_tracking.db (WAL Mode)
echo [*] Địa chỉ truy cập:   http://127.0.0.1:8000
echo.

cd /d "%~dp0"

:: Mở trình duyệt web sau 1.5 giây
start "" powershell -NoProfile -Command "Start-Sleep -Milliseconds 1500; Start-Process 'http://127.0.0.1:8000'"

:: Chạy server FastAPI qua python
python app.py

pause
