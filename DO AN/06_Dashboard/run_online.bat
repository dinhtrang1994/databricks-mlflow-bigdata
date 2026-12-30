@echo off
title Mo Cong Dashboard Online (Cloudflare Tunnel)
chcp 65001 >nul
cls

echo =======================================================================
echo   SAMSUNG GLOBAL SCM - LATE DELIVERY RISK ANALYTICS DASHBOARD
echo   Mo Cong Online Truc Tuyen Cho Moi Nguoi Truy Cap (Cloudflare Tunnel)
echo =======================================================================
echo.

cd /d "%~dp0"
python run_online_tunnel.py

pause
