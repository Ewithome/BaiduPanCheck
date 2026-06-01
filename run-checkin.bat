@echo off
setlocal

chcp 65001 >nul

echo [提示] 运行前请先关闭代理工具，避免 TLS 握手失败。
echo.

cd /d "%~dp0"

set "PROXY_DETECTED="
if defined HTTP_PROXY set "PROXY_DETECTED=1"
if defined HTTPS_PROXY set "PROXY_DETECTED=1"
if defined ALL_PROXY set "PROXY_DETECTED=1"
if defined http_proxy set "PROXY_DETECTED=1"
if defined https_proxy set "PROXY_DETECTED=1"
if defined all_proxy set "PROXY_DETECTED=1"

if defined PROXY_DETECTED (
    echo [提示] 检测到代理环境变量，可能导致百度网盘签到 TLS 握手失败。
    echo [提示] 请先关闭代理工具或清空 HTTP_PROXY/HTTPS_PROXY/ALL_PROXY 后再重试。
    echo.
)

"%~dp0python-3.9.8-embed-amd64-dwg\python.exe" BaiduPan-Checkin.py

pause
