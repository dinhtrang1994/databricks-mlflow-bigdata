@echo off
chcp 65001 > nul
title Databricks Audio Auto-Uploader Web MiniApp
echo ========================================================
echo   🚀 DATABRICKS AUDIO AUTO-UPLOADER WEB MINIAPP
echo ========================================================
echo.
echo Đang kiểm tra và khởi động Web Server...
echo Truy cập ứng dụng tại: http://127.0.0.1:8765
echo.

start "" "http://127.0.0.1:8765"
python app.py
pause
