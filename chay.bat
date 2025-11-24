@echo off
chcp 65001 >nul
REM GitHub Crawler - Script tiếng Việt

echo ========================================
echo 🚀 GitHub Dataset Crawler
echo ========================================
echo.

REM Kiểm tra Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ LỖI: Python chưa được cài đặt
    echo Vui lòng cài Python từ https://www.python.org/
    pause
    exit /b 1
)

echo ✅ Python đã cài đặt
python --version
echo.

REM Kiểm tra môi trường ảo
if not exist .venv (
    echo 📦 Đang tạo môi trường ảo...
    python -m venv .venv
    echo ✅ Đã tạo môi trường ảo
    echo.
    
    echo 📦 Đang cài đặt thư viện...
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    echo ✅ Đã cài đặt xong
    echo.
)

REM Menu chính
:menu
echo.
echo ========================================
echo 📋 MENU - Chọn chức năng:
echo ========================================
echo 1. Kiểm tra setup và kết nối GitHub
echo 2. Phân tích 1 repository
echo 3. Chạy test nhanh (50 repos, ~10 phút)
echo 4. Chạy full crawler (1500 repos, ~2-3 giờ)
echo 5. Xem kết quả dataset
echo 6. Thoát
echo.
set /p choice="👉 Nhập lựa chọn (1-6): "

if "%choice%"=="1" goto test
if "%choice%"=="2" goto analyze
if "%choice%"=="3" goto quick
if "%choice%"=="4" goto full
if "%choice%"=="5" goto view
if "%choice%"=="6" goto end

echo ❌ Lựa chọn không hợp lệ
goto menu

:test
echo.
echo 🔍 Đang kiểm tra setup...
.\.venv\Scripts\python.exe test_setup.py
pause
goto menu

:analyze
echo.
set /p repo="👉 Nhập tên repo (ví dụ: pallets/flask): "
.\.venv\Scripts\python.exe analyze_repo.py %repo%
pause
goto menu

:quick
echo.
echo ========================================
echo ⚡ TEST NHANH
echo ========================================
echo Sẽ crawl 50 repositories
echo Thời gian: ~10 phút
echo Output: dataset_test/
echo.
set /p confirm="Tiếp tục? (y/n): "
if /i "%confirm%" neq "y" goto menu

echo.
echo 🚀 Đang chạy test nhanh...
.\.venv\Scripts\python.exe quick_test.py
echo.
echo ========================================
echo ✅ Hoàn thành!
echo ========================================
pause
goto menu

:full
echo.
echo ========================================
echo 🚀 FULL CRAWLER
echo ========================================
echo Sẽ crawl ~1500 repositories
echo Thời gian: ~2-3 giờ
echo Output: dataset/
echo.
echo ⚠️  LƯU Ý: Quá trình này sẽ mất 2-3 giờ
echo Bạn có thể để máy chạy và đi làm việc khác
echo.
set /p confirm="Bắt đầu? (y/n): "
if /i "%confirm%" neq "y" goto menu

echo.
echo 🚀 Đang chạy crawler...
echo Vui lòng đợi...
.\.venv\Scripts\python.exe main.py
echo.
echo ========================================
echo ✅ Crawler hoàn thành!
echo ========================================
echo Kiểm tra:
echo   - Dataset: dataset\dataset_*.jsonl
echo   - Logs: logs\crawl_stats_*.json
pause
goto menu

:view
echo.
echo ========================================
echo 📊 KẾT QUẢ DATASET
echo ========================================

REM Kiểm tra file dataset
dir /b dataset\*.jsonl >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Chưa có dataset nào
    echo Chạy crawler trước: Chọn option 3 hoặc 4
    pause
    goto menu
)

echo 📁 Các file dataset:
dir /b dataset\*.jsonl
echo.

REM Đếm số dòng
for %%f in (dataset\*.jsonl) do (
    echo 📊 File: %%f
    for /f %%a in ('type "%%f" ^| find /c /v ""') do echo    Số repos: %%a
)

echo.
echo 💡 Để xem chi tiết, dùng PowerShell:
echo    Get-Content dataset\*.jsonl ^| Select -First 1 ^| ConvertFrom-Json ^| ConvertTo-Json -Depth 10
pause
goto menu

:end
echo.
echo 👋 Cảm ơn đã sử dụng!
echo.
exit /b 0
