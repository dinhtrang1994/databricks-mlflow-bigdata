@echo off
chcp 65001 > nul
title Dự Báo Chất Lượng Rượu Vang - MLOps
cd /d "%~dp0"
echo =====================================================================
echo   🍷 HỆ THỐNG DỰ BÁO CHẤT LƯỢNG RƯỢU VANG ĐỎ (MLOPS DATABRICKS)
echo =====================================================================
echo.
echo Đang khởi động máy chủ và tự động mở trình duyệt web...
echo Địa chỉ truy cập: http://localhost:8000
echo.
echo (Nhấn Ctrl + C trong cửa sổ này khi bạn muốn dừng máy chủ)
echo =====================================================================
echo.
python app.py
pause
