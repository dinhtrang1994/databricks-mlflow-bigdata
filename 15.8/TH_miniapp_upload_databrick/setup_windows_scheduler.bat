@echo off
chcp 65001 > nul
title Setup Windows Task Scheduler cho Databricks Uploader
echo ===================================================================
echo   ⏰ THIẾT LẬP TỰ ĐỘNG CHẠY HÀNG NGÀY (WINDOWS TASK SCHEDULER)
echo ===================================================================
echo.
echo Tác vụ: Databricks Audio Auto Upload (Chạy 02:00 AM mỗi ngày)
echo Thư mục thực thi: %~dp0
echo.

set SCRIPT_PATH=%~dp0audio_auto_uploader.py

schtasks /create /tn "Databricks Audio Auto Upload" /tr "python \"%SCRIPT_PATH%\"" /sc daily /st 02:00 /f

if %ERRORLEVEL% equ 0 (
    echo.
    echo ===================================================================
    echo ✅ ĐÃ TẠO TASK SCHEDULER THÀNH CÔNG!
    echo Hệ thống sẽ tự động quét và upload file âm thanh mỗi ngày lúc 2:00 AM.
    echo ===================================================================
) else (
    echo.
    echo ⚠️ Có lỗi khi tạo Task Scheduler. Vui lòng bấm chuột phải chọn "Run as Administrator" để chạy lại file này!
)

echo.
pause
